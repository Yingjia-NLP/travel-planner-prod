"""
Web search agents and tools for the travel_plan package.
"""

from agents import Agent, Runner, WebSearchTool, function_tool

from travel_plan.config import MODEL_NAME
from travel_plan.schemas import WebSearchResults


web_search_agent = Agent(
    name="Travel Web Search Agent",
    model=MODEL_NAME,
    instructions="""
You are a travel web research specialist.

Your responsibility is to search the web and summarize practical,
travel-relevant information.

Use web search when current or external information may matter, including:
- attraction opening hours
- ticket rules
- transportation updates
- local travel conditions
- hotel information
- restaurant information
- temporary closures
- travel advisories
- seasonal information
- local events

Rules:
- Prefer practical and useful travel information.
- Do not hallucinate facts.
- If information is uncertain or conflicting, explicitly say so.
- Use concise summaries.
- Return structured WebSearchResults.
""",
    tools=[
        WebSearchTool(search_context_size="medium"),
    ],
    output_type=WebSearchResults,
)


@function_tool
async def search_web_tool(query: str) -> WebSearchResults:
    """
    Search the web for current travel-related information.

    Use this tool when up-to-date or external information is required,
    including transportation, opening hours, restaurants,
    attractions, events, and temporary travel conditions.

    Do NOT use this tool for purely stable background knowledge.
    """
    prompt = f"""
Search the web for the following travel-related query.

Query:
{query}

Return concise, structured, practical travel information.
"""

    result = await Runner.run(
        web_search_agent,
        prompt,
    )

    return result.final_output