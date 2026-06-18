"""
High-quality demo entrypoint for HTML Product Agent.

Sample:
5-day Dominican Republic luxury culture + beach itinerary.
"""

import asyncio

from agents import Runner

from travel_plan.image_asset_builder import build_image_assets
from travel_plan.agents_html_product import html_product_agent
from travel_plan.schemas import (
    FullItinerary,
    DayPlan,
    ActivityBlock,
    MealBlock,
)


async def main():

    itinerary = FullItinerary(
        destination="Dominican Republic",
        duration_days=5,
        overall_strategy=(
            "A premium 5-day Dominican Republic itinerary designed as a culture-to-coast journey: "
            "begin with Santo Domingo’s Colonial Zone for historical depth and refined city dining, "
            "then transition to Punta Cana / Cap Cana for luxury resort comfort, beaches, Caribbean seafood, "
            "spa time, and a controlled final departure. The strategy is to avoid overpacking excursions, "
            "minimize transfer friction, use private transfers for comfort and safety, and create a polished "
            "balance between heritage, tropical leisure, and high-end hospitality."
        ),
        days=[
            DayPlan(
                day_number=1,
                theme="Arrival in Santo Domingo + Colonial Zone Orientation",
                morning=[
                    ActivityBlock(
                        title="Private Arrival Transfer and Hotel Check-In",
                        description=(
                            "Arrive in Santo Domingo and transfer directly to a premium hotel. "
                            "Use the first block to recover, refresh, and establish a comfortable base."
                        ),
                        location="Santo Domingo",
                        estimated_duration="1.5–2.5 hours",
                        notes=[
                            "Use a private transfer or hotel-arranged car for comfort and reliability.",
                            "Choose a premium hotel near the Colonial Zone, Piantini, or the Malecón depending on preferred style.",
                            "Keep arrival logistics calm; do not schedule a major museum immediately after arrival.",
                        ],
                    )
                ],
                afternoon=[
                    ActivityBlock(
                        title="Zona Colonial Orientation Walk",
                        description=(
                            "Take a curated first walk through Santo Domingo’s Colonial Zone, focusing on "
                            "historic streets, plazas, façades, and the atmosphere of the oldest European-built "
                            "urban core in the Americas."
                        ),
                        location="Zona Colonial, Santo Domingo",
                        estimated_duration="2–3 hours",
                        notes=[
                            "Best done with a local guide if you want higher historical quality.",
                            "Use café breaks to manage heat.",
                            "Treat this as orientation, not a checklist of every monument.",
                        ],
                    )
                ],
                evening=[
                    ActivityBlock(
                        title="Refined Dominican Welcome Dinner",
                        description=(
                            "Begin the trip with a polished Dominican or Caribbean dinner, ideally in or near "
                            "the Colonial Zone or a high-end Santo Domingo dining district."
                        ),
                        location="Santo Domingo",
                        estimated_duration="1.5–2 hours",
                        notes=[
                            "Reserve ahead for a quieter, higher-end experience.",
                            "Focus on Dominican flavors, seafood, plantain dishes, and modern Caribbean presentation.",
                        ],
                    )
                ],
                meals=[
                    MealBlock(
                        meal_type="dinner",
                        recommendation="Refined Dominican / Caribbean dinner in Santo Domingo.",
                        cuisine_or_theme="Dominican and Caribbean cuisine",
                        notes=[
                            "Choose quality and atmosphere over tourist-heavy locations.",
                            "Keep dinner close to the hotel or Colonial Zone to reduce evening transfer friction.",
                        ],
                    )
                ],
                transport_notes=[
                    "Use private transfer or hotel-arranged car from the airport.",
                    "Walk within the Colonial Zone during comfortable daylight hours.",
                    "Use taxi/private car after dark rather than extended walking.",
                ],
                pacing_notes=[
                    "Arrival day should feel elegant and low-friction; avoid over-scheduling.",
                ],
                backup_options=[
                    "If arrival is delayed, skip the orientation walk and do a short hotel-area dinner.",
                    "If weather is hot or rainy, replace the walk with a short café + scenic drive through the Colonial Zone.",
                ],
            ),

            DayPlan(
                day_number=2,
                theme="Santo Domingo Heritage, Architecture, and Waterfront Context",
                morning=[
                    ActivityBlock(
                        title="Alcázar de Colón",
                        description=(
                            "Visit one of Santo Domingo’s key colonial landmarks and use it as the historical "
                            "anchor for understanding the city’s early colonial power structure and architecture."
                        ),
                        location="Alcázar de Colón, Santo Domingo",
                        estimated_duration="1–1.5 hours",
                        notes=[
                            "Verify current opening hours before visiting.",
                            "Pair with a guide for better context.",
                        ],
                    ),
                    ActivityBlock(
                        title="Catedral Primada de América",
                        description=(
                            "Visit the cathedral area to understand the religious, civic, and architectural center "
                            "of the old colonial city."
                        ),
                        location="Catedral Primada de América, Santo Domingo",
                        estimated_duration="0.75–1 hour",
                        notes=[
                            "Dress respectfully.",
                            "Verify access and opening hours close to travel.",
                        ],
                    ),
                ],
                afternoon=[
                    ActivityBlock(
                        title="Museum or Cultural Stop in the Colonial Zone",
                        description=(
                            "Add one focused museum or cultural stop rather than trying to cover too much. "
                            "The goal is depth and context, not volume."
                        ),
                        location="Zona Colonial, Santo Domingo",
                        estimated_duration="1.5–2 hours",
                        notes=[
                            "Choose based on current opening hours and interest.",
                            "Use this indoor block to manage heat.",
                        ],
                    ),
                    ActivityBlock(
                        title="Malecón Scenic Drive or Waterfront Pause",
                        description=(
                            "Use the Malecón as a light scenic transition: oceanfront views, city scale, and a sense "
                            "of Santo Domingo beyond the Colonial Zone."
                        ),
                        location="Malecón, Santo Domingo",
                        estimated_duration="0.75–1.25 hours",
                        notes=[
                            "Do this as a short stop or drive, not a long exposed walk in heat.",
                        ],
                    ),
                ],
                evening=[
                    ActivityBlock(
                        title="High-End City Dinner",
                        description=(
                            "Close the Santo Domingo portion with a polished city dinner before shifting to the coast."
                        ),
                        location="Piantini or Santo Domingo upscale dining area",
                        estimated_duration="1.5–2.5 hours",
                        notes=[
                            "Reserve in advance.",
                            "This should be the strongest city dining experience of the trip.",
                        ],
                    )
                ],
                meals=[
                    MealBlock(
                        meal_type="lunch",
                        recommendation="Quiet lunch in or near the Colonial Zone.",
                        cuisine_or_theme="Dominican / Caribbean / light international",
                        notes=[
                            "Keep lunch convenient to reduce transfers.",
                        ],
                    ),
                    MealBlock(
                        meal_type="dinner",
                        recommendation="Upscale Santo Domingo dinner in Piantini or a premium dining district.",
                        cuisine_or_theme="Modern Dominican / Caribbean / seafood",
                        notes=[
                            "Reserve ahead; request a calmer table if possible.",
                        ],
                    ),
                ],
                transport_notes=[
                    "Use private car/taxi between hotel, Colonial Zone, Malecón, and dinner.",
                    "Walk selectively inside the Colonial Zone only.",
                ],
                pacing_notes=[
                    "This is the most culture-dense day; keep the evening comfortable and not too late.",
                ],
                backup_options=[
                    "If a museum is closed, extend the Colonial Zone walk with a guided architecture focus.",
                    "If heat is intense, shorten outdoor walking and shift more time indoors or to a hotel lounge.",
                ],
            ),

            DayPlan(
                day_number=3,
                theme="Transfer to Punta Cana / Cap Cana + Resort Arrival",
                morning=[
                    ActivityBlock(
                        title="Private Transfer to Punta Cana / Cap Cana",
                        description=(
                            "Depart Santo Domingo and transfer to the eastern coast. Treat the transfer as part of "
                            "the luxury experience by using a private car and avoiding unnecessary stops."
                        ),
                        location="Santo Domingo to Punta Cana / Cap Cana",
                        estimated_duration="2.5–3.5 hours",
                        notes=[
                            "Use a reputable private transfer.",
                            "Depart after breakfast to arrive with enough time to enjoy the resort.",
                            "Confirm travel time based on traffic and final hotel location.",
                        ],
                    )
                ],
                afternoon=[
                    ActivityBlock(
                        title="Luxury Resort Check-In and Beach Reset",
                        description=(
                            "Check into a luxury resort in Punta Cana or Cap Cana and use the afternoon for beach, pool, "
                            "or spa recovery."
                        ),
                        location="Punta Cana / Cap Cana",
                        estimated_duration="3–4 hours",
                        notes=[
                            "Choose Cap Cana for a more exclusive and controlled resort atmosphere.",
                            "Avoid booking a major excursion immediately after transfer.",
                        ],
                    )
                ],
                evening=[
                    ActivityBlock(
                        title="Caribbean Seafood Dinner at the Resort",
                        description=(
                            "Keep the first coast evening easy with a refined resort seafood or Caribbean dinner."
                        ),
                        location="Punta Cana / Cap Cana resort area",
                        estimated_duration="1.5–2 hours",
                        notes=[
                            "Reserve on-property or nearby if the resort requires dinner bookings.",
                            "This evening should feel restful, not logistically complex.",
                        ],
                    )
                ],
                meals=[
                    MealBlock(
                        meal_type="breakfast",
                        recommendation="Hotel breakfast in Santo Domingo before transfer.",
                        cuisine_or_theme="Hotel breakfast",
                        notes=[
                            "Eat before departure to avoid low-quality roadside stops.",
                        ],
                    ),
                    MealBlock(
                        meal_type="dinner",
                        recommendation="Resort seafood or Caribbean dinner.",
                        cuisine_or_theme="Seafood / Caribbean cuisine",
                        notes=[
                            "Prioritize atmosphere, ocean view, and low friction.",
                        ],
                    ),
                ],
                transport_notes=[
                    "Use private transfer from Santo Domingo to Punta Cana / Cap Cana.",
                    "Once at the resort, minimize off-property movement on arrival day.",
                ],
                pacing_notes=[
                    "This is a transition and recovery day; do not overload it.",
                ],
                backup_options=[
                    "If traffic delays arrival, skip spa/pool plans and keep only dinner.",
                    "If weather is poor, use resort spa, lounge, or indoor dining instead of beach time.",
                ],
            ),

            DayPlan(
                day_number=4,
                theme="Beach, Spa, and Selective Caribbean Leisure",
                morning=[
                    ActivityBlock(
                        title="Premium Beach Morning",
                        description=(
                            "Start with the best beach conditions: quieter morning light, lower heat, and a calmer resort atmosphere."
                        ),
                        location="Punta Cana / Cap Cana beach",
                        estimated_duration="2–3 hours",
                        notes=[
                            "Go early for better light and fewer crowds.",
                            "Use cabana or shaded seating if available.",
                        ],
                    )
                ],
                afternoon=[
                    ActivityBlock(
                        title="Spa or Pool Recovery Block",
                        description=(
                            "Use the afternoon for spa, pool, or private relaxation rather than forcing a long excursion."
                        ),
                        location="Luxury resort in Punta Cana / Cap Cana",
                        estimated_duration="2–3 hours",
                        notes=[
                            "Reserve spa treatments in advance.",
                            "This block is intentionally restorative.",
                        ],
                    ),
                    ActivityBlock(
                        title="Optional Short Excursion: Marina or Scenic Coastal Stop",
                        description=(
                            "If energy is high, add a short, controlled outing such as a marina visit, scenic coastal stop, "
                            "or curated resort-arranged activity."
                        ),
                        location="Cap Cana / Punta Cana area",
                        estimated_duration="1–2 hours",
                        notes=[
                            "Keep it optional.",
                            "Avoid long group excursions if the demo goal is luxury and control.",
                        ],
                    ),
                ],
                evening=[
                    ActivityBlock(
                        title="Signature Coastal Dinner",
                        description=(
                            "Make tonight the coast’s main dining highlight: seafood, Caribbean flavors, and a polished setting."
                        ),
                        location="Punta Cana / Cap Cana",
                        estimated_duration="2–2.5 hours",
                        notes=[
                            "Reserve ahead.",
                            "Choose a venue with strong service and atmosphere rather than relying only on views.",
                        ],
                    )
                ],
                meals=[
                    MealBlock(
                        meal_type="lunch",
                        recommendation="Light resort lunch or beachside lunch.",
                        cuisine_or_theme="Seafood / Caribbean / light Mediterranean",
                        notes=[
                            "Keep lunch light if planning a major dinner.",
                        ],
                    ),
                    MealBlock(
                        meal_type="dinner",
                        recommendation="Signature coastal seafood dinner.",
                        cuisine_or_theme="Seafood / Caribbean fine dining",
                        notes=[
                            "This should be the strongest resort-area dinner.",
                            "Reserve in advance.",
                        ],
                    ),
                ],
                transport_notes=[
                    "Stay mostly within the resort or Cap Cana area.",
                    "Use resort-arranged car for any short off-property movement.",
                ],
                pacing_notes=[
                    "This is the peak luxury relaxation day.",
                ],
                backup_options=[
                    "If beach weather is poor, shift to spa, lounge, and a longer dinner experience.",
                    "If the optional excursion feels too rushed, skip it entirely.",
                ],
            ),

            DayPlan(
                day_number=5,
                theme="Controlled Departure and Final Resort Morning",
                morning=[
                    ActivityBlock(
                        title="Final Beach Walk or Resort Breakfast",
                        description=(
                            "Use the final morning for a calm beach walk, slow breakfast, or one last poolside moment."
                        ),
                        location="Punta Cana / Cap Cana resort",
                        estimated_duration="1.5–2 hours",
                        notes=[
                            "Keep activities close to the resort.",
                            "Do not schedule distant excursions on departure day.",
                        ],
                    )
                ],
                afternoon=[
                    ActivityBlock(
                        title="Packing Buffer and Airport Transfer",
                        description=(
                            "Leave generous time for packing, checkout, and transfer to Punta Cana International Airport."
                        ),
                        location="Punta Cana International Airport",
                        estimated_duration="2–3 hours",
                        notes=[
                            "Use hotel-arranged car or private transfer.",
                            "Build buffer for airport procedures and traffic.",
                        ],
                    )
                ],
                evening=[],
                meals=[
                    MealBlock(
                        meal_type="breakfast",
                        recommendation="Slow resort breakfast.",
                        cuisine_or_theme="Resort breakfast",
                        notes=[
                            "Keep timing simple and relaxed.",
                        ],
                    )
                ],
                transport_notes=[
                    "Use private transfer to Punta Cana International Airport.",
                    "Avoid off-resort detours before departure.",
                ],
                pacing_notes=[
                    "Departure day should feel controlled and calm.",
                ],
                backup_options=[
                    "If flight is late, use resort lounge, spa, or pool rather than adding distant sightseeing.",
                ],
            ),
        ],
        booking_priorities=[
            "Book premium hotel in Santo Domingo with easy access to Colonial Zone or upscale dining areas.",
            "Book luxury resort in Punta Cana or Cap Cana; Cap Cana preferred for a more exclusive, controlled atmosphere.",
            "Arrange private transfer from Santo Domingo airport to hotel.",
            "Arrange private transfer from Santo Domingo to Punta Cana / Cap Cana.",
            "Reserve key dinners: Santo Domingo welcome dinner, Santo Domingo high-end city dinner, and Punta Cana signature coastal dinner.",
            "Verify opening hours for Alcázar de Colón, Catedral Primada de América, and any Colonial Zone museums.",
            "Reserve spa treatment or cabana if desired for the Punta Cana resort day.",
        ],
        important_notes=[
            "This itinerary is designed for premium comfort, not maximum sightseeing volume.",
            "Use private transfers for reliability, safety, and reduced friction.",
            "Santo Domingo should be treated as the culture and history anchor; Punta Cana / Cap Cana should be treated as the luxury relaxation anchor.",
            "Avoid long group excursions unless they clearly fit the luxury demo objective.",
            "Verify opening hours and reservation requirements close to travel because policies can change.",
            "For a polished demo, emphasize the transition from heritage intelligence to coastal luxury.",
        ],
        assumptions=[
            "No exact travel dates were provided.",
            "The traveler prefers luxury comfort, good food, controlled logistics, and balanced pacing.",
            "The trip uses Santo Domingo for culture/history and Punta Cana or Cap Cana for beach luxury.",
            "Private transfers are acceptable and preferred.",
            "The traveler wants a high-quality demo itinerary rather than a budget or backpacking plan.",
        ],
    )

    image_assets = build_image_assets(itinerary)

    print("\n===== IMAGE ASSETS =====\n")
    print(image_assets)

    prompt = f"""
Generate a premium McKinsey + Apple travel HTML product.

FullItinerary:
{itinerary.model_dump_json(indent=2)}

Verified image assets:
{image_assets}

Image rules:
- You MUST use verified image URLs from image_assets when available.
- If an activity title or location appears in image_assets, render an <img> tag using that URL inside smaller activity cards.
- Do NOT use large photo images as day hero sections.
- Day hero sections MUST use premium CSS visual panels only.
- If no verified image URL exists for an item, use a premium CSS visual panel.
- Do NOT use source.unsplash.com.
- Do NOT use random image services.
- Do NOT invent image URLs.
- Do NOT output broken <img> tags.

Product rules:
- The output must feel like a luxury travel intelligence product.
- The page should feel closer to Apple + McKinsey than a travel blog.
- Day sections should be executive modules, not simple morning/afternoon lists.
- Keep booking priorities, risks, assumptions, and verification requirements highly visible.

Return a TravelHTMLProduct.
"""

    result = await Runner.run(
        html_product_agent,
        prompt,
    )

    product = result.final_output

    print("\n===== TITLE =====\n")
    print(product.title)

    print("\n===== HTML PREVIEW =====\n")
    print(product.html[:2000])

    output_file = "dominican_republic_travel_product.html"

    with open(
        output_file,
        "w",
        encoding="utf-8",
    ) as f:
        f.write(product.html)

    print("\n===== SAVED =====\n")
    print(output_file)


if __name__ == "__main__":
    asyncio.run(main())