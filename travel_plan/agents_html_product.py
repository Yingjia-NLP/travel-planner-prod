"""
HTML product agent for infal itinerary presentation
"""

from pathlib import Path
from agents import Agent
from travel_plan.config import MODEL_NAME
from travel_plan.schemas import TravelHTMLProduct

PROMPT_PATH = (
    Path(__file__).parent
    / "prompts"
    / "html_product_agent.md"
)

HTML_PRODUCT_AGENT_INSTRUCTIONS = PROMPT_PATH.read_text(encoding='utf-8')

html_product_agent = Agent(
    name='HTML Travgel Product Agent',
    model=MODEL_NAME,
    instructions=HTML_PRODUCT_AGENT_INSTRUCTIONS,
    output_type=TravelHTMLProduct
)