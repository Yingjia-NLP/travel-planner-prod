"""
Test Entrypoint for step 10: Router Agent
"""

import asyncio
from agents import Runner
from travel_plan.agents_router import router_agent

TEST_REQUESTS = [
    "Plan a 7-day luxury trip to Jinan. I like architecture, shopping, and local food.",
    "Is Jinan worth visiting for someone who likes history and food?",
    "Where should I stay in Jinan if I want luxury hotels near Quancheng Square?",
    "Recommend high-end Lu cuisine restaurants in Jinan.",
    "Can I do Mount Tai as a day trip from Jinan?",
    "What is the weather like in Jinan next week?",
    "Make this itinerary more relaxed and reduce walking on Day 3.",
    "What is Baotu Spring?",
]

async def main():
    for user_request in TEST_REQUESTS:
        result = await Runner.run(
            router_agent,
            user_request
        )
        route_decision = result.final_output
        print("\n===== USER REQUEST =====")
        print(user_request)
        print("\n===== ROUTE DECISION =====")
        print(route_decision.model_dump_json(indent=2))

if __name__ == "__main__":
    asyncio.run(main())
