"""
Global configuration for the travel_plan package.
"""
import os
from dotenv import load_dotenv

load_dotenv(override=True)

OPENAI_API_KEY= os.getenv("OPENAI_API_KEY")
MODEL_NAME = "gpt-5.2"

if not OPENAI_API_KEY:
    raise ValueError(
        "JIA OPENAI_API_KEY is not set."
    )