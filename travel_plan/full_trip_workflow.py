"""
End-to-end travel planning workflow.
"""

from agents import Runner

from travel_plan.agents_trip_profile import trip_preference_agent
from travel_plan.context import TravelRunContext
from travel_plan.agents_destination_research import destination_research_agent
from travel_plan.agents_planner import planner_agent
from travel_plan.agents_parallel_research import (
    research_task_agent,
    parallel_research_aggregator_agent,
)
from travel_plan.schemas import WorkflowResult, TripProfile
from travel_plan.agents_itinerary_generator import itinerary_generator_agent
from travel_plan.agents_validator import itinerary_validator_agent
from travel_plan.image_asset_builder import build_image_assets
from travel_plan.agents_html_product import html_product_agent


def survey_to_trip_profile(
    survey_data: dict,
) -> TripProfile:
    constraints = []

    raw_constraints = survey_data.get(
        "constraints",
        "",
    ).strip()

    if raw_constraints:
        constraints.append(raw_constraints)

    return TripProfile(
        destination=survey_data["destination"],
        duration_days=int(
            survey_data["duration_days"]
        ),
        budget_level=survey_data["budget_level"],
        travel_style=survey_data["travel_style"],
        walking_tolerance=survey_data["walking_tolerance"],
        interests=survey_data["interests"],
        food_preferences=survey_data["food_preferences"],
        constraints=constraints,
    )


async def run_full_trip_workflow(
    user_request: str,
    output_file: str = "travel_product.html",
) -> WorkflowResult:
    """
    Natural-language entry point.
    """

    travel_context = TravelRunContext(
        original_user_request=user_request,
    )

    trip_profile_result = await Runner.run(
        trip_preference_agent,
        user_request,
        context=travel_context,
    )

    trip_profile = trip_profile_result.final_output

    return await run_full_trip_workflow_from_profile(
        trip_profile=trip_profile,
        original_user_request=user_request,
        output_file=output_file,
    )


async def run_full_trip_workflow_from_survey(
    survey_data: dict,
    output_file: str = "travel_product.html",
) -> WorkflowResult:
    """
    Structured survey entry point.
    """

    trip_profile = survey_to_trip_profile(
        survey_data
    )

    return await run_full_trip_workflow_from_profile(
        trip_profile=trip_profile,
        original_user_request=None,
        output_file=output_file,
    )


async def run_full_trip_workflow_from_profile(
    trip_profile: TripProfile,
    original_user_request: str | None = None,
    output_file: str = "travel_product.html",
) -> WorkflowResult:
    """
    Shared workflow after TripProfile is ready.
    """

    print("\n===== STEP 1: TRIP PROFILE =====\n")
    print(trip_profile.model_dump_json(indent=2))

    destination_prompt = f"""
Research the destination using this TripProfile.

TripProfile:
{trip_profile.model_dump_json(indent=2)}

Return a DestinationResearchBrief.
"""

    destination_result = await Runner.run(
        destination_research_agent,
        destination_prompt,
    )

    destination_research = destination_result.final_output

    print("\n===== STEP 2: DESTINATION RESEARCH =====\n")
    print(destination_research.model_dump_json(indent=2))

    planner_prompt = f"""
Create an ItineraryPlanningPlan using the structured inputs below.

TripProfile:
{trip_profile.model_dump_json(indent=2)}

DestinationResearchBrief:
{destination_research.model_dump_json(indent=2)}

Return an ItineraryPlanningPlan.
"""

    planner_result = await Runner.run(
        planner_agent,
        planner_prompt,
    )

    planning_plan = planner_result.final_output

    print("\n===== STEP 3: PLANNING PLAN =====\n")
    print(planning_plan.model_dump_json(indent=2))

    research_task_results = []

    for task in planning_plan.planning_tasks[:3]:
        task_prompt = f"""
Research this planning task for the travel workflow.

Destination:
{trip_profile.destination}

TripProfile:
{trip_profile.model_dump_json(indent=2)}

DestinationResearchBrief:
{destination_research.model_dump_json(indent=2)}

ItineraryPlanningPlan:
{planning_plan.model_dump_json(indent=2)}

PlanningTask:
{task.model_dump_json(indent=2)}

Return a ResearchTaskResult.
"""

        task_run_result = await Runner.run(
            research_task_agent,
            task_prompt,
        )

        research_task_result = task_run_result.final_output

        research_task_results.append(
            research_task_result
        )

        print(
            f"\n===== STEP 4 TASK COMPLETE: {task.task_name} =====\n"
        )

        print(
            research_task_result.model_dump_json(
                indent=2,
            )
        )

    aggregator_prompt = f"""
Combine the following ResearchTaskResult objects into a ParallelResearchBundle.

Destination:
{trip_profile.destination}

ResearchTaskResults:
{[item.model_dump() for item in research_task_results]}

Return a ParallelResearchBundle.
"""

    aggregator_result = await Runner.run(
        parallel_research_aggregator_agent,
        aggregator_prompt,
    )

    parallel_research = aggregator_result.final_output

    print("\n===== STEP 4: PARALLEL RESEARCH BUNDLE =====\n")
    print(parallel_research.model_dump_json(indent=2))

    itinerary_prompt = f"""
Generate a FullItinerary using the structured inputs below.

TripProfile:
{trip_profile.model_dump_json(indent=2)}

DestinationResearchBrief:
{destination_research.model_dump_json(indent=2)}

ItineraryPlanningPlan:
{planning_plan.model_dump_json(indent=2)}

ParallelResearchBundle:
{parallel_research.model_dump_json(indent=2)}

Return a FullItinerary.
"""

    itinerary_result = await Runner.run(
        itinerary_generator_agent,
        itinerary_prompt,
    )

    itinerary = itinerary_result.final_output

    print("\n========= STEP 5: FULL ITINERARY ==========\n")
    print(itinerary.model_dump_json(indent=2))

    validation_prompt = f"""
Validate the FullItinerary against the structured inputs.

TripProfile:
{trip_profile.model_dump_json(indent=2)}

DestinationResearchBrief:
{destination_research.model_dump_json(indent=2)}

ItineraryPlanningPlan:
{planning_plan.model_dump_json(indent=2)}

ParallelResearchBundle:
{parallel_research.model_dump_json(indent=2)}

FullItinerary:
{itinerary.model_dump_json(indent=2)}

Return an ItineraryValidationResult.
"""

    validation_run_result = await Runner.run(
        itinerary_validator_agent,
        validation_prompt,
    )

    validation_result = validation_run_result.final_output

    print("\n===== STEP 6: ITINERARY VALIDATION =====\n")
    print(validation_result.model_dump_json(indent=2))

    image_assets = build_image_assets(
        itinerary
    )

    print("\n===== STEP 7: IMAGE ASSETS =====\n")
    print(image_assets)

    html_prompt = f"""
Generate a premium McKinsey + Apple travel product.

FullItinerary:
{itinerary.model_dump_json(indent=2)}

Verified image assets:
{image_assets}

Image rules:
- Use verified image URLs from image_assets when available.
- Do NOT use large photo images as day hero sections.
- Day hero sections MUST use premium CSS visual panels only.
- Images may be used inside smaller activity cards when quality is acceptable.
- If no verified image URL exists, use a premium CSS visual panel.
- Do NOT use source.unsplash.com.
- Do NOT use random image services.
- Do NOT invent image URLs.
- Do NOT output broken <img> tags.

Return a TravelHTMLProduct.
"""

    html_result = await Runner.run(
        html_product_agent,
        html_prompt,
    )

    html_product = html_result.final_output

    print("\n===== STEP 8: HTML PRODUCT =====\n")
    print(html_product.title)

    with open(
        output_file,
        "w",
        encoding="utf-8",
    ) as f:
        f.write(html_product.html)

    print("\n===== HTML SAVED =====\n")
    print(output_file)

    return WorkflowResult(
        trip_profile=trip_profile,
        destination_research=destination_research,
        planning_plan=planning_plan,
        parallel_research=parallel_research,
        itinerary=itinerary,
        validation_result=validation_result,
        html_product=html_product,
        html_file=output_file,
        pdf_file=None,
    )