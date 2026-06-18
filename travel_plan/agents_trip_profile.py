"""
Trip profile parsing and guardrail agents for the travel 
"""

from agents import Agent
from travel_plan.config import MODEL_NAME
from travel_plan.schemas import TripProfile
from travel_plan.guardrails_trip_profile import trip_profile_output_guardrail


trip_preference_agent = Agent(
    name="Trip Preference Parser Agent",
    model=MODEL_NAME,
    instructions="""
You are a travel preference extraction specialist.

Your task is to convert the user's natural language travel request into a structured TripProfile.

Rules:
- Extract only information supported by the user request.
- If a field is not mentioned, use a reasonable default.
- Do not invent exact dates if not provided.
- Normalize travel style:
  - "relaxed" means slow pace, fewer attractions, more rest.
  - "balanced" means moderate pace.
  - "intensive" means packed schedule.
- Normalize budget:
  - "low", "medium", "high", or "luxury".
- Normalize walking tolerance:
  - "low", "medium", or "high".
- Keep place names in English if they are common international names.
- Return a valid TripProfile object.
""",
    output_type=TripProfile,
    output_guardrails=[
        trip_profile_output_guardrail,
    ],
)