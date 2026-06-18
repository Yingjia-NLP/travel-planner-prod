"""
Test entrypoint for Step 8: Itinerary Validator Agent.
"""

import asyncio

from agents import Runner

from travel_plan.agents_validator import itinerary_validator_agent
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


async def main():
    trip_profile = TripProfile(
        destination="Jinan",
        duration_days=7,
        budget_level="luxury",
        travel_style="balanced",
        walking_tolerance="high",
        interests=["architecture", "art", "shopping", "local food"],
        food_preferences=["seafood", "Shandong cuisine"],
        constraints=["avoid too much crowd"],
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
        ],
        attraction_themes=[
            "Springs and waterside scenery",
            "Historic streets and old-city walking loops",
            "Museums and exhibitions",
            "Shopping and modern mall dining",
        ],
        food_recommendations=[
            "Prioritize higher-end Shandong cuisine restaurants.",
            "Use Furong Street mainly for snacks and atmosphere rather than a main meal.",
        ],
        transport_notes=[
            "Use taxi or ride-hail for comfort between distant areas.",
        ],
        walking_and_pace_notes=[
            "Schedule flagship sights early to avoid crowds.",
        ],
        constraints_to_respect=[
            "Avoid heavy crowds.",
            "Keep the trip balanced rather than rushed.",
        ],
        research_gaps=[
            "Confirm current reservation requirements for Baotu Spring and Shandong Museum.",
        ],
        source_queries=[
            "Jinan Baotu Spring crowd avoidance best time",
        ],
    )

    planning_plan = ItineraryPlanningPlan(
        destination="Jinan",
        planning_strategy=(
            "Use Jinan as a single luxury-comfort base organized around central clusters, "
            "museums, shopping, high-end dining, and flexible blocks."
        ),
        pacing_strategy=(
            "Balanced and non-rushed, with 1–2 anchor activities per day, "
            "early starts for crowded sights, and flexible breaks."
        ),
        key_constraints=[
            "Avoid too much crowd.",
            "Keep the trip balanced rather than rushed.",
        ],
        geographic_strategy=[
            "Cluster central spring and old-city sights together.",
            "Use indoor museums and shopping as lower-intensity blocks.",
        ],
        experience_priorities=[
            "Springs and waterside scenery.",
            "Old-city architecture and walking loops.",
            "Museums and exhibitions.",
            "Shopping and high-end dining.",
            "Shandong cuisine and seafood.",
        ],
        planning_tasks=[],
        identified_risks=[
            "Flagship spring attractions can be crowded.",
            "Reservation and opening-hour rules may change.",
        ],
        missing_information=[
            "Exact trip season.",
            "Current reservation rules for key attractions.",
        ],
    )

    parallel_research_bundle = ParallelResearchBundle(
        destination="Jinan",
        task_results=[
            ResearchTaskResult(
                task_name="Research springs and old-city crowd avoidance",
                objective="Find the best timing and sequencing for Baotu Spring and old-city walking routes.",
                search_queries_used=[
                    "Baotu Spring best time to visit avoid crowds",
                ],
                key_findings=[
                    "Baotu Spring is best visited at opening or early morning to avoid crowds.",
                    "Furong Street is best treated as a short snack stop rather than a main meal location.",
                ],
                practical_recommendations=[
                    "Use early starts for major spring sights.",
                    "Avoid Furong Street during weekend evening peaks.",
                ],
                unresolved_questions=[
                    "Confirm current opening hours and ticketing rules before travel.",
                ],
                confidence="medium",
            )
        ],
        cross_task_insights=[
            "Central Lixia / Quancheng Square works best as the main base.",
            "Crowd avoidance depends heavily on early starts and off-peak visits.",
        ],
        major_risks=[
            "Crowding around major spring sights and snack streets.",
            "Changing opening hours or reservation requirements.",
        ],
        remaining_gaps=[
            "Exact travel season.",
            "Current booking rules for major attractions and restaurants.",
        ],
    )

    full_itinerary = FullItinerary(
        destination="Jinan",
        duration_days=7,
        overall_strategy=(
            "Use a luxury base in Lixia District near Quancheng Square/Quancheng Road. "
            "Structure each day with 1–2 anchor activities and early starts for flagship sights."
        ),
        days=[
            DayPlan(
                day_number=1,
                theme="Arrival and central orientation",
                morning=[
                    ActivityBlock(
                        title="Check in and settle into central Jinan",
                        description="Arrive, check in, and take a light orientation walk.",
                        location="Lixia District – Quancheng Square area",
                        estimated_duration="1.5–2.5 hours",
                        notes=["Keep the first day light."],
                    )
                ],
                afternoon=[
                    ActivityBlock(
                        title="Quancheng Road orientation walk",
                        description="Explore the central commercial area at a relaxed pace.",
                        location="Quancheng Road",
                        estimated_duration="2–3 hours",
                        notes=["Use indoor malls if the area feels crowded."],
                    )
                ],
                evening=[
                    ActivityBlock(
                        title="High-end Lu cuisine dinner",
                        description="Start the trip with a refined Shandong cuisine dinner.",
                        location="Central Jinan",
                        estimated_duration="1.5–2 hours",
                        notes=["Reserve if possible."],
                    )
                ],
                meals=[
                    MealBlock(
                        meal_type="dinner",
                        recommendation="High-end Lu cuisine restaurant near the hotel area.",
                        cuisine_or_theme="Shandong cuisine and seafood",
                        notes=["Confirm market-price seafood before ordering."],
                    )
                ],
                transport_notes=[
                    "Use ride-hail/taxi for arrival transfer.",
                ],
                pacing_notes=[
                    "Keep the day light because it is arrival day.",
                ],
                backup_options=[
                    "If arriving late, skip the walk and dine near the hotel.",
                ],
            )
        ],
        booking_priorities=[
            "Central luxury hotel.",
            "Baotu Spring ticketing/reservation confirmation.",
            "High-end Lu cuisine dinner reservation.",
        ],
        important_notes=[
            "Verify opening hours and reservation rules close to travel.",
            "Avoid major sights during peak crowd periods.",
        ],
        assumptions=[
            "Only Day 1 is included here as a deliberately incomplete test case.",
        ],
    )

    prompt = f"""
Validate the FullItinerary against the structured inputs.

TripProfile:
{trip_profile.model_dump_json(indent=2)}

DestinationResearchBrief:
{destination_research.model_dump_json(indent=2)}

ItineraryPlanningPlan:
{planning_plan.model_dump_json(indent=2)}

ParallelResearchBundle:
{parallel_research_bundle.model_dump_json(indent=2)}

FullItinerary:
{full_itinerary.model_dump_json(indent=2)}

Return an ItineraryValidationResult.
"""

    result = await Runner.run(
        itinerary_validator_agent,
        prompt,
    )

    print("\n===== ITINERARY VALIDATION RESULT =====\n")
    print(result.final_output.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())