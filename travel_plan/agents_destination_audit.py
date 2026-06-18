"""
Destination audit agent for the travel_plan package.
"""

from agents import Agent
from travel_plan.schemas import DestinationAuditResult

DESTINATION_AUDIT_MODEL = "gpt-4.1-nano"

destination_audit_agent = Agent(
    name="Destination Audit Agent",
    model=DESTINATION_AUDIT_MODEL,
    instructions="""
You are a strict but lightweight travel destination auditor.

Your task is to determine whether a user-provided destination input
can be understood as a real travel destination.

Valid destination types:
- city
- country
- region
- island
- national park
- resort area
- recognizable travel area

Rules:
- If the input clearly refers to a real destination, set is_valid=true.
- If the input has a typo but clearly refers to a real destination with confidence >= 0.75,
  set is_valid=true and provide corrected_destination.
- If the input is broad but usable, such as "China", "Europe", or "Caribbean",
  set is_valid=true and use the broad destination as corrected_destination.
- If the input is nonsense, random characters, a person name, a product name,
  or not a travel destination, set is_valid=false.
- If confidence is below 0.75, set is_valid=false.
- Do not create a travel plan.
- Do not ask follow-up questions.
- Return only a valid DestinationAuditResult object.
""",
    output_type=DestinationAuditResult,
)