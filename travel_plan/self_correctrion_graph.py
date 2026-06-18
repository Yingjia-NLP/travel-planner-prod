from typing import Literal
from agents import Runner
from langgraph.graph import END, START, StateGraph

from travel_plan.agents_itinerary_revision import itinerary_revision_agent
from travel_plan.agents_validator import itinerary_validator_agent
from travel_plan.schemas import TravelCorrectionState

async def validate_itinerary_node(
        state: TravelCorrectionState
) -> dict:
    """
    validate the current itinerary
    """
    prompt = f"""
Validate the FullItinearary against the structured inputs.

TripProfile:
{state.trip_profile.model_dump_json(indent=2)}

DestinationResearchBrief:
{state.destination_research.model_dump_json(indent=2)}

ItineraryPlanningPlan:
{state.planning_plan.model_dump_json(indent=2)}

ParallelResearchBundle:
{state.parallel_research_bundle.model_dump_json(indent=2)}

FullItinerary:
{state.itinerary.model_dump_json(indent=2)}


Return an ItinearyValidationResult
"""
    result = await Runner.run(
        itinerary_validator_agent,
        prompt
    )

    validation_result = result.final_output

    if validation_result.is_valid:
        status = 'valid'
    
    elif state.retry_count >= state.max_retries:
        status = "failed_after_retries"
    
    else:
        status = "needs_revision"

    return {
        'validation_result': validation_result,
        "status": status
    }

async def revise_itinerary_node(
        state: TravelCorrectionState
) -> dict:
    """
    Revise the itinerary based on validation issues.
    """

    prompt = f"""
Revise the FullItinerary using the validation result.

TripProfile:
{state.trip_profile.model_dump_json(indent=2)}

DestinationResearchBrief:
{state.destination_research.model_dump_json(indent=2)}

ItineraryPlanningPlan:
{state.planning_plan.model_dump_json(indent=2)}

ParallelResearchBundle:
{state.parallel_research_bundle.model_dump_json(indent=2)}

Current FullItinerary:
{state.itinerary.model_dump_json(indent=2)}

ItineraryValidationResult:
{state.validation_result.model_dump_json(indent=2)}

Return a revised FullItinerary
"""
    result = await Runner.run(itinerary_revision_agent, prompt)
    revised_itinerary = result.final_output
    revision_note = (
        f"Revision {state.retry_count + 1}: "
        f"Fixed validation issues and regenerated itinerary."
    )

    return {
        "itinerary": revised_itinerary,
        'retry_count': state.retry_count + 1,
        'status': "needs_validation",
        "revision_history": state.revision_history + [revision_note]
    }


def route_after_validation(
    state: TravelCorrectionState,
) -> Literal["revise_itinerary", "__end__"]:
    if state.status == "needs_revision":
        return "revise_itinerary"
    return "__end__"

def build_self_correction_graph():
    graph = StateGraph(TravelCorrectionState)
    graph.add_node("validate_itinerary", validate_itinerary_node)
    graph.add_node("revise_itinerary", revise_itinerary_node)
    graph.add_edge(START, "validate_itinerary")
    graph.add_conditional_edges(
        "validate_itinerary",
        route_after_validation,
        {
            "revise_itinerary": "revise_itinerary",
            "__end__": END,
        },
    )
    graph.add_edge("revise_itinerary", "validate_itinerary")
    return graph.compile()