"""
Test entrypoint for Step 9C: LangGraph Self-Correction Loop.
"""

import asyncio

from travel_plan.schemas import TravelCorrectionState
from travel_plan.schemas import (
    ActivityBlock,
    DayPlan,
    DestinationResearchBrief,
    FullItinerary,
    ItineraryPlanningPlan,
    MealBlock,
    ParallelResearchBundle,
    ResearchTaskResult,
    TripProfile,
)
from travel_plan.self_correctrion_graph import (
    build_self_correction_graph,
)


async def main():

    # -----------------------------
    # Step 1: Trip Profile
    # -----------------------------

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

    # -----------------------------
    # Step 2: Destination Research
    # -----------------------------

    destination_research = DestinationResearchBrief(
        destination="Jinan",
        overview=(
            "Jinan is suitable for a balanced luxury trip focused on springs, "
            "old-city walks, museums, shopping, and Shandong cuisine."
        ),
        recommended_areas=[
            "Lixia District – Quancheng Square / Quancheng Road",
            "Daming Lake fringe",
        ],
        attraction_themes=[
            "Springs and waterside scenery",
            "Historic streets and old-city walking loops",
            "Museums and exhibitions",
            "Shopping and modern mall dining",
        ],
        food_recommendations=[
            "Prioritize higher-end Shandong cuisine restaurants.",
            "Use Furong Street mainly for snacks and atmosphere.",
        ],
        transport_notes=[
            "Use taxi or ride-hail between distant clusters.",
        ],
        walking_and_pace_notes=[
            "Start major sights early to reduce crowd exposure.",
        ],
        constraints_to_respect=[
            "Avoid heavy crowds.",
            "Keep the trip balanced rather than rushed.",
        ],
        research_gaps=[
            "Confirm attraction reservation rules before travel.",
        ],
        source_queries=[
            "Jinan crowd avoidance Baotu Spring best time",
        ],
    )

    # -----------------------------
    # Step 3: Planning Plan
    # -----------------------------

    planning_plan = ItineraryPlanningPlan(
        destination="Jinan",
        planning_strategy=(
            "Use a central luxury base and geographically grouped sightseeing."
        ),
        pacing_strategy=(
            "Balanced pace with 1–2 anchor activities per day."
        ),
        key_constraints=[
            "Avoid too much crowd.",
            "Keep the trip balanced.",
        ],
        geographic_strategy=[
            "Cluster springs and old-city areas together.",
            "Use museums and malls as lower-intensity indoor blocks.",
        ],
        experience_priorities=[
            "Architecture",
            "Springs",
            "Museums",
            "Luxury dining",
        ],
        planning_tasks=[],
        identified_risks=[
            "Crowding around major spring attractions.",
        ],
        missing_information=[
            "Exact travel dates.",
        ],
    )

    # -----------------------------
    # Step 4: Parallel Research Bundle
    # -----------------------------

    parallel_research_bundle = ParallelResearchBundle(
        destination="Jinan",
        task_results=[
            ResearchTaskResult(
                task_name="Research crowd avoidance",
                objective="Reduce crowd exposure at major sights.",
                search_queries_used=[
                    "Baotu Spring best time avoid crowds",
                ],
                key_findings=[
                    "Early mornings are significantly quieter.",
                ],
                practical_recommendations=[
                    "Visit Baotu Spring at opening time.",
                ],
                unresolved_questions=[
                    "Exact seasonal opening hours.",
                ],
                confidence="medium",
            )
        ],
        cross_task_insights=[
            "Central hotel location minimizes transfers.",
        ],
        major_risks=[
            "Weekend evening crowd surges.",
        ],
        remaining_gaps=[
            "Current reservation requirements.",
        ],
    )

    # -----------------------------
    # Step 5: Intentionally incomplete itinerary
    # -----------------------------

    incomplete_itinerary = FullItinerary(
        destination="Jinan",
        duration_days=7,
        overall_strategy=(
            "Luxury central-base itinerary with balanced pacing."
        ),
        days=[
            DayPlan(
                day_number=1,
                theme="Arrival and orientation",
                morning=[
                    ActivityBlock(
                        title="Hotel check-in",
                        description="Arrive and settle into hotel.",
                        location="Quancheng Square area",
                        estimated_duration="1–2 hours",
                        notes=[],
                    )
                ],
                afternoon=[],
                evening=[],
                meals=[
                    MealBlock(
                        meal_type="dinner",
                        recommendation="High-end Lu cuisine dinner",
                        cuisine_or_theme="Shandong cuisine",
                        notes=[],
                    )
                ],
                transport_notes=[],
                pacing_notes=[],
                backup_options=[],
            )
        ],
        booking_priorities=[],
        important_notes=[],
        assumptions=[
            "This is intentionally incomplete for testing."
        ],
    )

    # -----------------------------
    # Step 6: Build graph
    # -----------------------------

    app = build_self_correction_graph()

    # -----------------------------
    # Step 7: Initial graph state
    # -----------------------------

    initial_state = TravelCorrectionState(
        trip_profile=trip_profile,
        destination_research=destination_research,
        planning_plan=planning_plan,
        parallel_research_bundle=parallel_research_bundle,
        itinerary=incomplete_itinerary,
        retry_count=0,
        max_retries=2,
    )

    # -----------------------------
    # Step 8: Run graph
    # -----------------------------

    final_state = await app.ainvoke(initial_state)

    # -----------------------------
    # Step 9: Print outputs
    # -----------------------------

    print("\n===== FINAL STATUS =====\n")
    print(final_state["status"])

    print("\n===== RETRY COUNT =====\n")
    print(final_state["retry_count"])

    print("\n===== REVISION HISTORY =====\n")
    print(final_state["revision_history"])

    print("\n===== FINAL VALIDATION RESULT =====\n")
    print(
        final_state["validation_result"].model_dump_json(
            indent=2
        )
    )

    print("\n===== FINAL ITINERARY =====\n")
    print(
        final_state["itinerary"].model_dump_json(
            indent=2
        )
    )


if __name__ == "__main__":
    asyncio.run(main())