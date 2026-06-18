"""
Output guardrails for TripProfile parsing.
"""

from agents import (
    Agent,
    GuardrailFunctionOutput,
    Runner,
    RunContextWrapper,
    output_guardrail,
)

from travel_plan.context import TravelRunContext
from travel_plan.schemas import (
    TripProfile,
    TripProfileGuardrailCheck,
)
from travel_plan.agents_guardrail import trip_profile_guardrail_agent


@output_guardrail
async def trip_profile_output_guardrail(
    ctx: RunContextWrapper[TravelRunContext],
    agent: Agent,
    output: TripProfile,
) -> GuardrailFunctionOutput:
    """
    Validate whether the generated TripProfile is faithful to the original user request.
    """

    guardrail_input = f"""
Original user request:
{ctx.context.original_user_request}

Generated TripProfile:
{output.model_dump_json(indent=2)}

Check whether the generated TripProfile is faithful, conservative, and usable.
"""

    result = await Runner.run(
        trip_profile_guardrail_agent,
        guardrail_input,
        context=ctx.context,
    )

    check: TripProfileGuardrailCheck = result.final_output

    return GuardrailFunctionOutput(
        output_info=check,
        tripwire_triggered=not check.is_valid,
    )