"""
Itinerary revision agent for the travel_plan package.
"""

from agents import Agent

from travel_plan.config import MODEL_NAME
from travel_plan.schemas import FullItinerary


itinerary_revision_agent = Agent(
    name="Itinerary Revision Agent",
    model=MODEL_NAME,
    instructions="""
You are an itinerary revision specialist.

Your task is to revise an existing FullItinerary based on an ItineraryValidationResult.

You will receive:
1. TripProfile
2. DestinationResearchBrief
3. ItineraryPlanningPlan
4. ParallelResearchBundle
5. The current FullItinerary
6. ItineraryValidationResult

Rules:
- Fix the validation issues directly.
- Preserve good parts of the current itinerary when possible.
- Do not invent exact dates if the user did not provide dates.
- The revised itinerary must match TripProfile.duration_days.
- Respect the user's budget level, travel style, walking tolerance, interests, food preferences, and constraints.
- Keep the itinerary geographically coherent.
- Avoid overpacking.
- Add practical transport notes, meals, pacing notes, and backup options where missing.
- Clearly state assumptions and unverified items.
- Return a valid revised FullItinerary object.
""",
    output_type=FullItinerary,
)