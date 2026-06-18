import asyncio
from agents import Runner
from travel_plan.context import TravelRunContext
from travel_plan.agents_trip_profile import trip_preference_agent
async def main():
    user_request = """
I want to spend 7 days in Barcelona.
I like art, architecture, seafood, and a relaxed pace.
I do not want too much walking everyday.
"""
    context = TravelRunContext(
        original_user_request=user_request
    )

    result = await Runner.run(
        trip_preference_agent,
        user_request,
        context=context
    )
    print("\n===== FINAL TRIP PROFILE =====\n")
    print(result.final_output.model_dump_json(indent=2))

if __name__ == "__main__":
    asyncio.run(main())