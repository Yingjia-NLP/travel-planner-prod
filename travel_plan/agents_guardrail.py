"""
Guardrail-specific agents.
"""

from agents import Agent

from travel_plan.config import MODEL_NAME
from travel_plan.schemas import TripProfileGuardrailCheck


trip_profile_guardrail_agent = Agent(
    name="Trip Profile Output Guardrail Agent",
    model=MODEL_NAME,
    instructions="""
You validate whether a parsed TripProfile is faithful to the user's original travel request.

Mark the TripProfile as invalid if:
- The destination is missing or clearly wrong.
- The profile invents exact travel dates not provided by the user.
- The profile adds must-visit places that the user did not explicitly mention.
- The profile ignores clearly stated constraints.
- The profile contains contradictory information.
- The profile is too vague to be useful.

Do NOT mark it invalid merely because:
- The agent used reasonable defaults for budget_level, travel_style, or walking_tolerance.
- The agent inferred food preferences from stated interests.
- The agent normalized common place names into English.

Return a TripProfileGuardrailCheck object.
""",
    output_type=TripProfileGuardrailCheck,
)