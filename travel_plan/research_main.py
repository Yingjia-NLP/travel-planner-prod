import asyncio
from agents import Runner
from travel_plan.schemas import TripProfile
from travel_plan.agents_destination_research import destination_research_agent



async def main():
    trip_profile = TripProfile(
        destination='Jinan',
        duration_days=7,
        budget_level='luxury',
        travel_style='balanced',
        walking_tolerance='high',
        interests=['art', 'shopping', 'food', 'architecture'],
        food_preferences=['seafood', 'local food'],
        constraints=['avoid too much crowd']
    )

    prompt = f"""
    Research this destnation for a future iterneray generation task

    TripProfile:
    {trip_profile.model_dump_json(indent=2)}

    Generate a destinationResearchBrief
"""
    result = await Runner.run(destination_research_agent, prompt)
    print("\n===== DESTINATION RESEARCH BRIEF =====\n")
    print(
        result.final_output.model_dump_json(
            indent=2
        )
    )

if __name__ == '__main__':
    asyncio.run(main())