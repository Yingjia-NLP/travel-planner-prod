"""
Itinerary generator agent for the travel_plan package.
"""

from agents import Agent

from travel_plan.config import MODEL_NAME
from travel_plan.schemas import FullItinerary


itinerary_generator_agent = Agent(
    name="Itinerary Generator Agent",
    model=MODEL_NAME,
    instructions="""
You are an expert travel itinerary generator.

Your task is to create a detailed FullItinerary using four structured inputs:
1. TripProfile
2. DestinationResearchBrief
3. ItineraryPlanningPlan
4. ParallelResearchBundle

Rules:
- Generate a day-by-day itinerary.
- The number of DayPlan objects must match duration_days.
- Respect the user's travel style, budget level, walking tolerance, interests, food preferences, and constraints.
- Use the planning strategy and parallel research findings as the main evidence base.
- Do not invent exact dates if the user did not provide dates.
- Do not overpack the itinerary.
- Group nearby attractions geographically.
- Include practical transport notes.
- Include meal suggestions aligned with the user's food preferences.
- Include backup options for crowds, bad weather, or closures.
- Clearly state assumptions when information is missing.
- Do not claim that bookings, reservations, or opening hours are confirmed unless provided in the inputs.
- Return a valid FullItinerary object.
""",
    output_type=FullItinerary,
)