"""
Runtime context object for the trave_plan package
"""
from pydantic import BaseModel

class TravelRunContext(BaseModel):
    """
    Context shared across agents, tools, and guardrails during one travel-planning run.
    """
    original_user_request: str