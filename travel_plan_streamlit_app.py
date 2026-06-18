from pathlib import Path
from datetime import date, timedelta
from travel_plan.agents_destination_audit import destination_audit_agent
from travel_plan.destinations import KNOWN_DESTINATIONS
import streamlit as st
from rapidfuzz import process, fuzz
from agents import Runner
import re
import time
import asyncio
from travel_plan.job_manager import create_job
from travel_plan.background_runner import start_job_in_background
def is_valid_email(email: str) -> bool:
    email = email.strip()
    if not email:
        return False
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.match(pattern, email) is not None


def audit_destination(destination: str):
    raw_destination = destination.strip()

    if not raw_destination:
        return None, False

    result = process.extractOne(
        raw_destination,
        KNOWN_DESTINATIONS,
        scorer=fuzz.WRatio,
    )

    if result is None:

        return None, False

    matched_destination, score, _ = result

    if score >= 75:
        was_corrected = (
            matched_destination.lower()
            != raw_destination.lower()
        )
        return matched_destination, was_corrected

    return None, False

st.set_page_config(
    page_title="Luxury Travel Planner",
    page_icon="✈️",
    layout="wide",
)


HERO_IMAGE_PATH = Path("assets/hero-road.jpeg")


st.markdown(
    """
<style>
:root {
    --primary: #019fda;
    --primary-dark: #017fac;
    --primary-soft: #e8f8fd;
    --text: #1d1d1f;
    --secondary-text: #3a3a3c;
    --muted: #6e6e73;
    --bg: #f5f7fa;
    --surface: rgba(255,255,255,0.86);
    --border: rgba(1,159,218,0.16);
}

html, body, [class*="css"] {
    font-family:
        -apple-system,
        BlinkMacSystemFont,
        "SF Pro Display",
        "Segoe UI",
        sans-serif;
}

.stApp {
    background:
        radial-gradient(
            circle at 18% 0%,
            rgba(1,159,218,0.16),
            transparent 34%
        ),
        linear-gradient(
            180deg,
            #f5f7fa 0%,
            #ffffff 100%
        );
    color: var(--text);
}

.block-container {
    max-width: 1220px;
    padding-top: 2.5rem;
    padding-bottom: 5rem;
}

/* Hero */

.hero-wrap {
    position: relative;
    border-radius: 40px;
    overflow: hidden;
    margin-bottom: 36px;
    box-shadow: 0 34px 90px rgba(1,159,218,0.18);
    border: 1px solid rgba(255,255,255,0.45);
}

.hero-overlay {
    position: absolute;
    inset: 0;
    background:
        linear-gradient(
            90deg,
            rgba(6,8,18,0.72) 0%,
            rgba(6,8,18,0.42) 45%,
            rgba(6,8,18,0.10) 100%
        );
}



.hero-copy {
    position: absolute;
    z-index: 2;
    left: 56px;
    bottom: 56px;
    max-width: 820px;
}

.kicker {
    color: #1d1d1f;
    font-size: 20px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.16em;
    margin-bottom: 14px;
}

.hero-copy h1 {

    font-size: 72px;
    line-height: 1.02;
    letter-spacing: -0.055em;
    margin: 0;
    font-weight: 850;
    background:
        linear-gradient(
            135deg,
            #0f172a 0%,
            #111827 20%,
            #312e81 50%,
            #6d28d9 80%,
            #9333ea 100%
        );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow:

        0 0 1px rgba(255,255,255,0.25),

        0 8px 30px rgba(0,0,0,0.35);
}

.hero-copy p {

    color: #ffffff !important;
    font-size: 22px;
    line-height: 1.7;
    font-weight: 600;
    max-width: 760px;
    text-shadow:
        0 3px 18px rgba(0,0,0,0.60);
    opacity: 1;
}

.metric-row {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    margin-top: 24px;
}

.pill {
    display: inline-block;
    padding: 8px 14px;
    border-radius: 999px;
    background: var(--primary-soft);
    color: var(--primary-dark);
    font-size: 13px;
    font-weight: 750;
    border: 1px solid rgba(1,159,218,0.16);
    margin-right: 8px;
    margin-bottom: 8px;
}

.hero-pill {
    background: rgba(255,255,255,0.18);
    color: white;
    border: 1px solid rgba(255,255,255,0.30);
    backdrop-filter: blur(18px);
}

/* Form */

div[data-testid="stForm"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 32px;
    padding: 32px;
    box-shadow: 0 22px 48px rgba(1,159,218,0.08);
}

label,
div[data-testid="stWidgetLabel"] {
    color: var(--text) !important;
    font-weight: 700 !important;
}

p,
.stMarkdown,
.stCaption {
    color: var(--secondary-text) !important;
}

div[data-testid="stCaptionContainer"] {
    color: var(--muted) !important;
}

/* Inputs */

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: white !important;
    color: var(--text) !important;
    border-radius: 16px !important;
    border: 1px solid rgba(1,159,218,0.20) !important;
}

.stTextInput input:focus,
.stNumberInput input:focus,
.stTextArea textarea:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 3px rgba(1,159,218,0.15) !important;
}

.stSelectbox div[data-baseweb="select"],
.stMultiSelect div[data-baseweb="select"] {
    background: white !important;
    border-radius: 16px !important;
    border: 1px solid rgba(1,159,218,0.20) !important;
}

span[data-baseweb="tag"] {
    background: var(--primary-soft) !important;
    color: var(--primary-dark) !important;
    border: 1px solid rgba(1,159,218,0.16) !important;
}

/* Button */

.stButton button,
.stFormSubmitButton button {
    background:
        linear-gradient(
            135deg,
            #019fda,
            #017fac
        ) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 999px !important;
    font-weight: 800 !important;
    padding: 0.8rem 1.55rem !important;
    box-shadow:
        0 14px 32px rgba(1,159,218,0.28);
}

/* 强制按钮内所有文字变白 */

.stButton button *,
.stFormSubmitButton button * {

    color: #ffffff !important;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background:
        linear-gradient(
            135deg,
            #05abe8,
            #017fac
        ) !important;
    color: white !important;
}

/* Side cards */

.card {
    background: rgba(255,255,255,0.84);
    border: 1px solid var(--border);
    border-radius: 28px;
    padding: 28px;
    margin-bottom: 20px;
    box-shadow: 0 18px 36px rgba(1,159,218,0.06);
}

.card h3 {
    color: var(--text);
    margin-top: 0;
    margin-bottom: 10px;
    font-size: 24px;
    letter-spacing: -0.03em;
}

.card p {
    color: var(--muted) !important;
    line-height: 1.6;
}

.small-muted {
    color: var(--muted);
    font-size: 14px;
}

img {
    display: block;
}

/* Mobile */

@media (max-width: 900px) {
    .hero-copy {
        left: 28px;
        bottom: 32px;
        right: 28px;
    }

    .hero-copy h1 {
        font-size: 44px;
    }

    .hero-copy p {
        font-size: 17px;
    }
}

/* Remove ugly red select focus */

div[data-baseweb="select"] {
    border-color:
        #d1d1d6 !important;
    box-shadow:
        none !important;
}

div[data-baseweb="select"]:focus,
div[data-baseweb="select"]:focus-within {
    border-color:
        #d1d1d6 !important;
    box-shadow:
        0 0 0 3px rgba(209,209,214,0.25) !important;
    outline: none !important;
}

/* Streamlit Selectbox Override */

.stSelectbox * {
    border-color:
        #d1d1d6 !important;
}

.stSelectbox *:focus {
    outline: none !important;
    border-color:
        #d1d1d6 !important;
    box-shadow:
        0 0 0 3px
        rgba(209,209,214,0.25) !important;
}

/* Force Streamlit / BaseWeb select focus border to gray */

div[data-baseweb="select"] > div {
    border-color: #d1d1d6 !important;
    box-shadow: none !important;
}

div[data-baseweb="select"] > div:focus,
div[data-baseweb="select"] > div:focus-within {
    border-color: #d1d1d6 !important;
    box-shadow: 0 0 0 3px rgba(209,209,214,0.28) !important;
    outline: none !important;
}

.stMultiSelect [data-baseweb="select"] > div,
.stSelectbox [data-baseweb="select"] > div {
    border-color: #d1d1d6 !important;
}

.stMultiSelect [data-baseweb="select"] > div:focus-within,
.stSelectbox [data-baseweb="select"] > div:focus-within {
    border-color: #d1d1d6 !important;
    box-shadow: 0 0 0 3px rgba(209,209,214,0.28) !important;
    outline: none !important;
}

/* Remove red invalid/focus outline from any inner BaseWeb input */
.stMultiSelect input:focus,
.stSelectbox input:focus {
    outline: none !important;
    box-shadow: none !important;
}


/* Submission animation */

.submit-panel {
    margin-top: 32px;
    padding: 34px;
    border-radius: 34px;
    background:
        linear-gradient(
            135deg,
            rgba(255,255,255,0.96),
            rgba(255,255,255,0.78)
        );
    border: 1px solid rgba(1,159,218,0.18);
    box-shadow: 0 30px 80px rgba(1,159,218,0.16);
    animation: popIn 520ms ease-out;
}

.submit-kicker {
    color: #019fda;
    font-size: 13px;
    font-weight: 850;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.submit-title {
    color: #1d1d1f;
    font-size: 34px;
    font-weight: 850;
    letter-spacing: -0.04em;
    margin-bottom: 10px;
}

.submit-subtitle {
    color: #6e6e73;
    font-size: 17px;
    line-height: 1.6;
    margin-bottom: 26px;
}

.progress-track {
    height: 10px;
    border-radius: 999px;
    background: #eef2f5;
    overflow: hidden;
    margin-bottom: 26px;
}

.progress-fill {
    height: 100%;
    width: 100%;
    border-radius: 999px;
    background:
        linear-gradient(
            90deg,
            #019fda,
            #8b5cf6,
            #019fda
        );
    background-size: 200% 100%;
    animation: shimmer 1.4s linear infinite;
}

.step-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 14px;
}

.submit-step {
    padding: 18px;
    border-radius: 22px;
    background: rgba(232,248,253,0.72);
    border: 1px solid rgba(1,159,218,0.12);
    animation: floatUp 700ms ease-out both;
}

.submit-step:nth-child(1) { animation-delay: 0ms; }
.submit-step:nth-child(2) { animation-delay: 120ms; }
.submit-step:nth-child(3) { animation-delay: 240ms; }
.submit-step:nth-child(4) { animation-delay: 360ms; }

.step-icon {
    width: 34px;
    height: 34px;
    border-radius: 50%;
    background: linear-gradient(135deg, #019fda, #017fac);
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 850;
    margin-bottom: 12px;
}

.step-title {
    color: #1d1d1f;
    font-weight: 800;
    font-size: 15px;
    margin-bottom: 4px;
}

.step-desc {
    color: #6e6e73;
    font-size: 13px;
    line-height: 1.45;
}

@keyframes popIn {
    from {
        opacity: 0;
        transform: translateY(18px) scale(0.98);
    }
    to {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

@keyframes shimmer {
    from {
        background-position: 0% 50%;
    }
    to {
        background-position: 200% 50%;
    }
}

@keyframes floatUp {
    from {
        opacity: 0;
        transform: translateY(14px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}


/* Audit / validation */
.audit-panel {
    margin-top: 26px;
    padding: 24px;
    border-radius: 26px;
    background: rgba(255,255,255,0.92);
    border: 1px solid rgba(220,38,38,0.28);
    box-shadow: 0 18px 42px rgba(220,38,38,0.08);
}

.audit-title {
    color: #991b1b;
    font-weight: 850;
    font-size: 20px;
    letter-spacing: -0.02em;
    margin-bottom: 8px;
}

.audit-text {
    color: #7f1d1d;
    font-size: 15px;
    line-height: 1.55;
}

.trip-window-note {
    margin-top: 8px;
    padding: 12px 14px;
    border-radius: 16px;
    background: rgba(232,248,253,0.75);
    border: 1px solid rgba(1,159,218,0.14);
    color: #017fac;
    font-weight: 650;
    font-size: 14px;
}

</style>
""",
    unsafe_allow_html=True,
)


# Hero image section
if HERO_IMAGE_PATH.exists():
    st.markdown('<div class="hero-wrap">', unsafe_allow_html=True)
    st.image(
        str(HERO_IMAGE_PATH),
        use_container_width=True,
    )
    st.markdown(
        """
        <div class="hero-overlay"></div>
        <div class="hero-copy">
            <div class="kicker">For Jia and his friends</div>
            <h1>Design a trip that feels personal, polished, and effortless.</h1>
            <p>
                Build a premium travel brief from structured preferences.
                Turn travel intent into strategy, logistics, reservations,
                pacing, food, shopping, and a beautiful final itinerary.
            </p>
            <div class="metric-row">
                <div class="pill hero-pill">Multi-Agent Intelligence</div>
                <div class="pill hero-pill">Personalized Planning</div>
                <div class="pill hero-pill">Premium Travel Products</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)
else:
    st.warning(
        "Hero image not found. Put your image at assets/hero-road.jpeg"
    )


left, right = st.columns(
    [1.35, 0.85],
    gap="large",
)


with left:
    with st.form("travel_survey"):

        st.markdown("### Trip Survey")
        st.caption(
            "Let's plan together!"
        )

        col1, col2, col3 = st.columns([1.15, 1, 0.85])

        with col1:
            destination = st.text_input(
                "Destination *",
                value="Barcelona",
                placeholder="e.g. Barcelona",
            )

        with col2:
            departure_date = st.date_input(
                "Departure Date *",
                value=date.today(),
            )

        with col3:
            duration_days = st.number_input(
                "Duration *",
                min_value=1,
                max_value=30,
                value=7,
                step=1,
            )

        return_date = departure_date + timedelta(
            days=int(duration_days) - 1,
        )

        email = st.text_input(
            "Email *",
            placeholder="e.g. jia@example.com",
        )


        st.markdown(
            f"""
<div class="trip-window-note">
    Trip window: {departure_date.isoformat()} → {return_date.isoformat()}
</div>
""",
            unsafe_allow_html=True,
        )

        col3, col4, col5 = st.columns(3)

        with col3:
            budget_level = st.selectbox(
                "Budget *",
                [
                    "low",
                    "medium",
                    "high",
                    "luxury",
                ],
                index=3,
            )

        with col4:
            travel_style = st.selectbox(
                "Pace *",
                [
                    "relaxed",
                    "balanced",
                    "intensive",
                ],
                index=1,
            )

        with col5:
            walking_tolerance = st.selectbox(
                "Walking *",
                [
                    "low",
                    "medium",
                    "high",
                ],
                index=1,
            )

        interests = st.multiselect(
            "Experience priorities *",
            [
                "architecture",
                "shopping",
                "local food",
                "art",
                "museums",
                "history",
                "nature",
                "beach",
                "nightlife",
                "spa",
                "photography",
            ],
            default=[
                "architecture",
                "shopping",
                "local food",
            ],
        )

        food_preferences = st.multiselect(
            "Food preferences *",
            [
                "local food",
                "fine dining",
                "seafood",
                "street food",
                "wine",
                "desserts",
                "vegetarian",
                "coffee",
                "markets",
            ],
            default=[
                "local food",
                "fine dining",
            ],
        )

        hotel_preferences = st.multiselect(
            "Hotel preferences *",
            [
                "quiet room",
                "luxury hotel",
                "boutique hotel",
                "rooftop pool",
                "spa",
                "central location",
                "large room",
                "classic grand hotel",
                "modern design hotel",
            ],
            default=[
                "luxury hotel",
                "quiet room",
                "central location",
            ],
        )

        transport_preferences = st.multiselect(
            "Transport preferences *",
            [
                "taxi / ride-hail",
                "private transfer",
                "metro",
                "walking",
                "private driver",
                "airport express",
            ],
            default=[
                "taxi / ride-hail",
                "private transfer",
            ],
        )

        constraints = st.text_area(
            "Constraints or special notes",
            placeholder=(
                "e.g. avoid too much crowd, no early mornings, "
                "prefer quiet restaurants..."
            ),
            height=120,
        )

        submitted = st.form_submit_button(
            "Generate Travel Plan"
        )


with right:
    st.markdown(
        """
<div class="card">
    <h3>What this form controls</h3>
    <p>
        These inputs replace vague natural-language extraction.
        The workflow becomes more stable because user intent is collected directly.
    </p>
    <div class="metric-row">
        <div class="pill">TripProfile</div>
        <div class="pill">Research</div>
        <div class="pill">Itinerary</div>
        <div class="pill">HTML</div>
    </div>
</div>

<div class="card">
    <h3>Current step</h3>
    <p>
        This version previews the survey data and generates a workflow-ready request.
        The next step will connect this interface to the full agent workflow.
    </p>
    <p class="small-muted">
        UI first. Workflow connection second.
    </p>
</div>
""",
        unsafe_allow_html=True,
    )


if submitted:
    validation_errors = []

    corrected_destination = None
    destination_correction = False
    destination_audit_reason = None

    if not is_valid_email(email):
        validation_errors.append(
            "A valid email address is required so we can send your travel report."
        )

    if not destination.strip():
        validation_errors.append(
            "Destination is required. Please enter a city, region, or country."
        )
    else:
        corrected_destination, destination_correction = audit_destination(
            destination,
        )

        if corrected_destination is None:
            with st.spinner("Auditing destination with nano agent..."):
                audit_result = asyncio.run(
                    Runner.run(
                        destination_audit_agent,
                        f"Audit this destination input: {destination.strip()}",
                    )
                )

            destination_audit = audit_result.final_output

            if (
                not destination_audit.is_valid
                or destination_audit.confidence < 0.75
            ):
                validation_errors.append(
                    "Destination is not recognizable. Please correct it before continuing."
                )
                destination_audit_reason = destination_audit.reason
            else:
                corrected_destination = (
                    destination_audit.corrected_destination
                    or destination.strip()
                )
                destination_correction = (
                    corrected_destination.strip().lower()
                    != destination.strip().lower()
                )
                destination_audit_reason = destination_audit.reason


    if not interests:
        validation_errors.append(
            "Experience priorities are required. Please select at least one interest."
        )

    if not food_preferences:
        validation_errors.append(
            "Food preferences are required. Please select at least one food preference."
        )

    if not hotel_preferences:
        validation_errors.append(
            "Hotel preferences are required. Please select at least one hotel preference."
        )

    if not transport_preferences:
        validation_errors.append(
            "Transport preferences are required. Please select at least one transport preference."
        )

    if validation_errors:
        st.markdown(
            """
<div class="audit-panel">
    <div class="audit-title">Please complete the required fields.</div>
    <div class="audit-text">
        Destination, dates, duration, style, interests, food, hotel, and transport are mandatory.
        Constraints / special notes are optional.
    </div>
</div>
""",
            unsafe_allow_html=True,
        )

        for error in validation_errors:
            st.error(error)

        if destination_audit_reason:
            st.error(destination_audit_reason)

        st.stop()

    if destination_correction:
        st.info(
            f"Destination audit: corrected '{destination.strip()}' to '{corrected_destination}'."
        )

    survey_data = {
        "destination": corrected_destination,
        "departure_date": departure_date.isoformat(),
        "return_date": return_date.isoformat(),
        "duration_days": int(duration_days),
        "budget_level": budget_level,
        "travel_style": travel_style,
        "walking_tolerance": walking_tolerance,
        "interests": interests,
        "food_preferences": food_preferences,
        "hotel_preferences": hotel_preferences,
        "transport_preferences": transport_preferences,
        "constraints": constraints,
    }

    generated_request = (
        f"Plan a {budget_level} {int(duration_days)}-day trip "
        f"to {corrected_destination}. "
        f"Departure date is {departure_date.isoformat()} "
        f"and return date is {return_date.isoformat()}. "
        f"The plan must account for seasonality, weather, daylight hours, "
        f"crowd patterns, and seasonal opening-hour differences. "
        f"The traveler prefers a {travel_style} pace, "
        f"has {walking_tolerance} walking tolerance, "
        f"and is interested in "
        f"{', '.join(interests)}. "
        f"Food preferences include "
        f"{', '.join(food_preferences)}. "
        f"Hotel preferences include "
        f"{', '.join(hotel_preferences)}. "
        f"Transport preferences include "
        f"{', '.join(transport_preferences)}."
    )

    if constraints.strip():
        generated_request += (
            f" Special notes: {constraints.strip()}"
        )

    popup = st.empty()

    with popup.container():
        st.markdown("## Building your premium travel brief")
        st.caption(
            "Your preferences are being transformed into destination intelligence, itinerary strategy, and a polished final product."
        )

        progress = st.progress(0)

        steps = [
            "Auditing required fields and destination spelling",
            "Structuring your seasonal travel profile",
            "Collecting destination intelligence",
            "Designing route, pacing, and priorities",
            "Preparing the final travel product",
        ]

        for i, step in enumerate(steps, start=1):
            st.write(f"✓ {step}")
            progress.progress(i / len(steps))
            time.sleep(0.55)

    time.sleep(0.5)

    popup.empty()

    job_id = create_job(
        email=email.strip(),
        survey_data=survey_data,
        generated_request=generated_request,
    )

    start_job_in_background(
        job_id
    )

    st.success(
        f"""
    Travel request submitted successfully.

    Reference ID:
    {job_id}

    Your travel report will be delivered to:

    {email.strip()}
    """
    )