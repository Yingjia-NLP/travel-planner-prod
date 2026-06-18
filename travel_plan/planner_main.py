"""
Test entrypoint for the Planner Agent.
"""

import asyncio

from agents import Runner

from travel_plan.schemas import (
    TripProfile,
    DestinationResearchBrief,
)
from travel_plan.agents_planner import planner_agent


async def main():
    trip_profile = TripProfile(
        destination="Jinan",
        duration_days=7,
        budget_level="luxury",
        travel_style="balanced",
        walking_tolerance="high",
        interests=[
            "architecture",
            "art",
            "shopping",
            "local food",
        ],
        food_preferences=[
            "seafood",
            "Shandong cuisine",
        ],
        constraints=[
            "avoid too much crowd",
        ],
    )

    destination_research = DestinationResearchBrief(
        destination="Jinan",
        overview="Jinan is a strong 7-day base for a balanced, luxury-leaning trip focused on springs, old-city walks, museums, shopping, and Shandong cuisine.",
        recommended_areas=[
            "Lixia District – Quancheng Square / Quancheng Road",
            "Daming Lake fringe",
            "Shizhong District central area",
        ],
        attraction_themes=[
            "Springs and waterside scenery",
            "Historic streets and old-city walking loops",
            "Museums and exhibitions",
            "Shopping and modern mall dining",
            "Optional Mount Tai day trip",
        ],
        food_recommendations=[
            "Prioritize higher-end Shandong cuisine restaurants.",
            "Try sweet-and-sour carp, nine-turn large intestine, and scallion-braised sea cucumber.",
            "Use Furong Street mainly for snacks and atmosphere rather than a main meal.",
        ],
        transport_notes=[
            "Use taxi or ride-hail for comfort and to reduce unnecessary walking between distant areas.",
            "Cluster central attractions around Quancheng Square, Baotu Spring, Black Tiger Spring, Furong Street, and Daming Lake.",
            "Mount Tai is possible as a day trip by high-speed rail, but requires additional local transfer time.",
        ],
        walking_and_pace_notes=[
            "High walking tolerance allows connected old-city loops.",
            "To avoid crowds, schedule flagship sights early in the day.",
            "Avoid packing too many major sights into one day.",
        ],
        constraints_to_respect=[
            "Avoid heavy crowds.",
            "Keep the trip balanced rather than rushed.",
            "Use luxury budget for comfort, hotel location, and better dining.",
        ],
        research_gaps=[
            "Confirm current reservation requirements for Baotu Spring, Qianfo Mountain, and Shandong Museum.",
            "Verify exact opening hours before final itinerary generation.",
        ],
        source_queries=[
            "Jinan best areas to stay Quancheng Square luxury hotels",
            "Jinan Baotu Spring Daming Lake crowd avoidance best time",
            "Jinan Lu cuisine recommended dishes seafood",
        ],
    )

    prompt = f"""
Create an itinerary planning plan.

TripProfile:
{trip_profile.model_dump_json(indent=2)}

DestinationResearchBrief:
{destination_research.model_dump_json(indent=2)}

Remember:
- Do not create the final itinerary.
- Create a structured planning strategy only.
"""

    result = await Runner.run(
        planner_agent,
        prompt,
    )

    print("\n===== ITINERARY PLANNING PLAN =====\n")
    print(result.final_output.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())