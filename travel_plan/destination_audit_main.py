import asyncio, os
from agents import Runner
from travel_plan.agents_destination_audit import destination_audit_agent
from dotenv import load_dotenv


load_dotenv(override=True)
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')


async def main():
    result = await Runner.run(
        destination_audit_agent,
        "Audit this destination input: Barcelnoa",
    )

    print(result.final_output.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())