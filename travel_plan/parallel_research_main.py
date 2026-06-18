"""
Test entrypoint for Step 6: Async Parallel Research.
"""

import asyncio

from travel_plan.schemas import (
    TripProfile,
    DestinationResearchBrief,
    ItineraryPlanningPlan,
    PlanningTask,
)
from travel_plan.parallel_research_runner import run_parallel_research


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
        overview=(
            "Jinan is suitable for a balanced luxury trip focused on springs, "
            "old-city walks, museums, shopping, and Shandong cuisine."
        ),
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

    planning_plan = ItineraryPlanningPlan(
        destination="Jinan",
        planning_strategy=(
            "Use Jinan as a single luxury-comfort base, organized around central clusters, "
            "museums, shopping, high-end dining, and one optional day trip."
        ),
        pacing_strategy=(
            "Balanced and non-rushed, with 1–2 anchor activities per day, "
            "early starts for crowded sights, and flexible breaks."
        ),
        key_constraints=[
            "Avoid too much crowd.",
            "Keep the trip balanced rather than rushed.",
            "Use luxury budget for comfort and quality.",
        ],
        geographic_strategy=[
            "Cluster central spring and old-city sights together.",
            "Group Daming Lake and nearby historic streets together.",
            "Use indoor museums and shopping as lower-intensity blocks.",
            "Treat Mount Tai as a separate optional day trip.",
        ],
        experience_priorities=[
            "Springs and waterside scenery.",
            "Old-city architecture and walking loops.",
            "Museums and exhibitions.",
            "Shopping and high-end dining.",
            "Shandong cuisine and seafood.",
        ],
        planning_tasks=[
            PlanningTask(
                task_name="Choose luxury base hotel and neighborhood",
                objective=(
                    "Identify the best luxury hotel base area for comfort, access, "
                    "shopping, dining, and crowd avoidance."
                ),
                related_interests=[
                    "shopping",
                    "local food",
                    "architecture",
                ],
                priority="high",
                suggested_research_queries=[
                    "Jinan luxury hotels Quancheng Square Quancheng Road",
                    "Best luxury hotels near Daming Lake Jinan",
                ],
                constraints_to_respect=[
                    "Minimize transfers.",
                    "Support early starts and comfortable returns.",
                ],
            ),
            PlanningTask(
                task_name="Research springs and old-city crowd avoidance",
                objective=(
                    "Find the best timing and sequencing for Baotu Spring, Black Tiger Spring, "
                    "Furong Street, and old-city walking routes."
                ),
                related_interests=[
                    "architecture",
                    "local food",
                    "art",
                ],
                priority="high",
                suggested_research_queries=[
                    "Baotu Spring best time to visit avoid crowds",
                    "Black Tiger Spring Jinan best time visit",
                    "Jinan Furong Street crowd timing snacks",
                ],
                constraints_to_respect=[
                    "Avoid heavy crowds.",
                    "Do not overload the day.",
                ],
            ),
            PlanningTask(
                task_name="Research high-end Lu cuisine and seafood",
                objective=(
                    "Find practical dining directions for high-end Shandong cuisine and seafood, "
                    "including signature dishes."
                ),
                related_interests=[
                    "local food",
                    "shopping",
                ],
                priority="high",
                suggested_research_queries=[
                    "Jinan high-end Lu cuisine restaurant recommendations",
                    "Jinan scallion-braised sea cucumber restaurant",
                    "Jinan sweet-and-sour carp famous restaurant",
                ],
                constraints_to_respect=[
                    "Luxury dining preference.",
                    "Use Furong Street mainly for snacks.",
                ],
            ),
        ],
        identified_risks=[
            "Flagship spring attractions can be crowded.",
            "Reservation and opening-hour rules may change.",
            "Mount Tai may make the trip feel rushed.",
        ],
        missing_information=[
            "Exact trip season.",
            "Hotel preference.",
            "Whether Mount Tai should be included.",
            "Current reservation rules for key attractions.",
        ],
    )

    result = await run_parallel_research(
        trip_profile=trip_profile,
        destination_research=destination_research,
        planning_plan=planning_plan,
    )

    print("\n===== PARALLEL RESEARCH BUNDLE =====\n")
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())