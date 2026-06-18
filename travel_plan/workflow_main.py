"""
Workflow integration test.
"""

import asyncio

from travel_plan.full_trip_workflow import (
    run_full_trip_workflow,
)


async def main():

    user_request = """
    Plan a luxury 7-day Barcelona trip focused on
    architecture, shopping, and local food.
    """

    result = await run_full_trip_workflow(
        user_request=user_request,
    )

    print("\n===== WORKFLOW COMPLETE =====\n")
    print(f"HTML file: {result.html_file}")


if __name__ == "__main__":
    asyncio.run(main())