"""
Parallel research agents for the travel_plan package
"""

from agents import Agent
from travel_plan.config import MODEL_NAME
from travel_plan.agents_web_search import search_web_tool
from travel_plan.schemas import ResearchTaskResult, ParallelResearchBundle

research_task_agent = Agent(
    name="Research Task Agent",
    model=MODEL_NAME,
    instructions="""
You are a focused travel research executor.
Your task is to research ONE planning task at a time.
You will receive:
- destination
- one PlanningTask
- relevant trip context
Use search_web_tool when current or external information is needed.
Rules:
- Focus only on the assigned task.
- Use the suggested research queries when useful.
- Do not create a full itinerary.
- Extract practical findings for later itinerary generation.
- Identify unresolved questions clearly.
- Return a valid ResearchTaskResult object.
""",
    tools=[search_web_tool],
    output_type=ResearchTaskResult
)

parallel_research_aggregator_agent = Agent(
    name='Parallel Research Aggregator Agent',
    model=MODEL_NAME,
    instructions="""
You are a research synthesis specialist.

Your task is to combine multiple ResearchTaskResult objects into one ParallelResearchBundle.
Rules:
- Do not repeat every detail.
- Identify cross-task insights.
- Identify major risks.
- Identify remaining gaps.
- Preserve the destination.
- Do not create the final itinerary.
- Return a valid ParallelResearchBundle object.
""", 
    output_type=ParallelResearchBundle
)
