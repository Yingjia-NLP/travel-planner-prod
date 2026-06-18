"""
Test entrypoint for Step 7: Itinerary Generator.
"""

import asyncio

from agents import Runner

from travel_plan.agents_itinerary_generator import itinerary_generator_agent
from travel_plan.schemas import (
    TripProfile,
    DestinationResearchBrief,
    ItineraryPlanningPlan,
    PlanningTask,
    ResearchTaskResult,
    ParallelResearchBundle,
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
        overview="Jinan is suitable for a balanced luxury trip focused on springs, old-city walks, museums, shopping, and Shandong cuisine.",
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
        ],
        food_recommendations=[
            "Prioritize higher-end Shandong cuisine restaurants.",
            "Try sweet-and-sour carp, nine-turn large intestine, and scallion-braised sea cucumber.",
            "Use Furong Street mainly for snacks and atmosphere rather than a main meal.",
        ],
        transport_notes=[
            "Use taxi or ride-hail for comfort between distant areas.",
            "Cluster central attractions around Quancheng Square, Baotu Spring, Black Tiger Spring, Furong Street, and Daming Lake.",
        ],
        walking_and_pace_notes=[
            "High walking tolerance allows connected old-city loops.",
            "Schedule flagship sights early to avoid crowds.",
        ],
        constraints_to_respect=[
            "Avoid heavy crowds.",
            "Keep the trip balanced rather than rushed.",
        ],
        research_gaps=[
            "Confirm current reservation requirements for Baotu Spring and Shandong Museum.",
            "Verify exact opening hours before final itinerary generation.",
        ],
        source_queries=[
            "Jinan best areas to stay Quancheng Square luxury hotels",
            "Jinan Baotu Spring crowd avoidance best time",
        ],
    )

    planning_plan = ItineraryPlanningPlan(
        destination="Jinan",
        planning_strategy="Use Jinan as a single luxury-comfort base organized around central clusters, museums, shopping, high-end dining, and optional flexible blocks.",
        pacing_strategy="Balanced and non-rushed, with 1–2 anchor activities per day, early starts for crowded sights, and flexible breaks.",
        key_constraints=[
            "Avoid too much crowd.",
            "Keep the trip balanced rather than rushed.",
            "Use luxury budget for comfort and quality.",
        ],
        geographic_strategy=[
            "Cluster central spring and old-city sights together.",
            "Group Daming Lake and nearby historic streets together.",
            "Use indoor museums and shopping as lower-intensity blocks.",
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
                objective="Identify the best luxury hotel base area for comfort, access, shopping, dining, and crowd avoidance.",
                related_interests=["shopping", "local food", "architecture"],
                priority="high",
                suggested_research_queries=[
                    "Jinan luxury hotels Quancheng Square Quancheng Road",
                ],
                constraints_to_respect=[
                    "Minimize transfers.",
                    "Support early starts and comfortable returns.",
                ],
            )
        ],
        identified_risks=[
            "Flagship spring attractions can be crowded.",
            "Reservation and opening-hour rules may change.",
        ],
        missing_information=[
            "Exact trip season.",
            "Hotel preference.",
            "Current reservation rules for key attractions.",
        ],
    )

    parallel_research_bundle = ParallelResearchBundle(
        destination="Jinan",
        task_results=[
            ResearchTaskResult(
                task_name="Choose luxury base hotel and neighborhood",
                objective="Identify the best luxury hotel base area for comfort, access, shopping, dining, and crowd avoidance.",
                search_queries_used=[
                    "Jinan luxury hotel Quancheng Square Quancheng Road",
                ],
                key_findings=[
                    "The central core around Quancheng Square / Quancheng Road in Lixia District is the best base for luxury sightseeing, shopping, and dining.",
                    "InterContinental Jinan City Center, Shangri-La Jinan, and Sofitel Jinan Silver Plaza are strong hotel candidates.",
                    "Quancheng Square and Furong Street can be crowded on weekend evenings.",
                ],
                practical_recommendations=[
                    "Stay in Lixia District near Quancheng Square / Quancheng Road.",
                    "Use ride-hailing between distant clusters.",
                    "Schedule Baotu Spring early in the morning on a weekday if possible.",
                ],
                unresolved_questions=[
                    "Confirm final hotel choice and current attraction reservation rules.",
                ],
                confidence="high",
            ),
            ResearchTaskResult(
                task_name="Research springs and old-city crowd avoidance",
                objective="Find the best timing and sequencing for Baotu Spring, Black Tiger Spring, Furong Street, and old-city walking routes.",
                search_queries_used=[
                    "Baotu Spring best time to visit avoid crowds",
                    "Furong Street Jinan crowd timing snacks",
                ],
                key_findings=[
                    "Baotu Spring is best visited at opening or early morning to avoid crowds.",
                    "Furong Street is best treated as a short snack stop rather than a main meal location.",
                    "A logical central loop is Baotu Spring, Quancheng Square, Black Tiger Spring, Furong Street, and Daming Lake.",
                ],
                practical_recommendations=[
                    "Use early starts for major spring sights.",
                    "Keep Furong Street as a short optional snack stop.",
                    "Avoid stacking too many major sights into one day.",
                ],
                unresolved_questions=[
                    "Confirm current opening hours and ticketing rules before travel.",
                ],
                confidence="medium",
            ),
            ResearchTaskResult(
                task_name="Research high-end Lu cuisine and seafood",
                objective="Find practical dining directions for high-end Shandong cuisine and seafood, including signature dishes.",
                search_queries_used=[
                    "Jinan high-end Lu cuisine restaurant recommendations",
                ],
                key_findings=[
                    "High-end Lu cuisine and seafood options cluster around central Jinan and major malls.",
                    "Signature dishes include sweet-and-sour carp, nine-turn large intestine, and scallion-braised sea cucumber.",
                    "Private rooms and reservations are useful for luxury dining.",
                ],
                practical_recommendations=[
                    "Plan one fine-dining Lu cuisine dinner.",
                    "Use Furong Street only for snacks.",
                    "Confirm seafood pricing and restaurant reservations in advance.",
                ],
                unresolved_questions=[
                    "Confirm exact restaurant choice, current hours, and reservation availability.",
                ],
                confidence="medium",
            ),
        ],
        cross_task_insights=[
            "Central Lixia / Quancheng Square works best as the main base.",
            "Crowd avoidance depends heavily on early starts and off-peak visits.",
            "Luxury comfort should come from hotel location, ride-hailing, and reserved dining.",
        ],
        major_risks=[
            "Crowding around major spring sights and snack streets.",
            "Changing opening hours or reservation requirements.",
            "Restaurant availability and pricing uncertainty.",
        ],
        remaining_gaps=[
            "Exact travel season.",
            "Final hotel choice.",
            "Current booking rules for major attractions and restaurants.",
        ],
    )

    prompt = f"""
Generate a FullItinerary using the structured inputs below.

TripProfile:
{trip_profile.model_dump_json(indent=2)}

DestinationResearchBrief:
{destination_research.model_dump_json(indent=2)}

ItineraryPlanningPlan:
{planning_plan.model_dump_json(indent=2)}

ParallelResearchBundle:
{parallel_research_bundle.model_dump_json(indent=2)}

Return a FullItinerary.
"""

    result = await Runner.run(
        itinerary_generator_agent,
        prompt,
    )

    print("\n===== FULL ITINERARY =====\n")
    print(result.final_output.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())