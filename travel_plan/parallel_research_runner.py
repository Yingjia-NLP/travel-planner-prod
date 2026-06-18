import asyncio
from agents import Runner
from travel_plan.schemas import TripProfile, DestinationResearchBrief, ItineraryPlanningPlan, PlanningTask, ResearchTaskResult, ParallelResearchBundle
from travel_plan.agents_parallel_research import research_task_agent, parallel_research_aggregator_agent

async def run_single_research_task(
        trip_profile: TripProfile,
        destination_research: DestinationResearchBrief,
        planning_task: PlanningTask,
) -> ResearchTaskResult:
    """
    Execute one PlanningTask through the Research Task Agent.
    """
    prompt = f"""
Research this single planning task.

TripProfile:
{trip_profile.model_dump_json(indent=2)}

DestinationReseearchBrief:
{destination_research.model_dump_json(indent=2)}

PlanningTask:
{planning_task.model_dump_json(indent=2)}

Return a ResearchTaskResult
"""
    result = await Runner.run(research_task_agent, prompt)
    return result.final_output


async def run_parallel_research(
        trip_profile: TripProfile,
        destination_research: DestinationResearchBrief,
        planning_plan: ItineraryPlanningPlan
) -> ParallelResearchBundle:
    """
    Execute all planning tasks in parallel, then aggregate the result
    """

    tasks = [
        asyncio.create_task(
            run_single_research_task(
                trip_profile=trip_profile,
                destination_research=destination_research,
                planning_task=planning_task
            )
        )
        for planning_task in planning_plan.planning_tasks
    ]

    task_results = await asyncio.gather(*tasks)

    aggregation_prompt = f"""
Aggregate these parallel research results.

Destination:
{planning_plan.destination}

ResearchTaskResults:
{[result.model_dump for result in task_results]}

Return a ParallelResearchBundle.
"""
    aggregation_result = await Runner.run(
        parallel_research_aggregator_agent,
        aggregation_prompt
    )

    return aggregation_result.final_output