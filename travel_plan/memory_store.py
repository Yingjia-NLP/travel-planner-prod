"""
Simple JSON-based memory store for traveler preferences.

This is intentionally lightweight.
It can later be replaced by SQLite, Postgres or vector database
"""

import json
from pathlib import Path
from travel_plan.schemas import TravelerPreferenceProfile


MEMORY_FILE = Path('travel_plan_memory.json')

def load_memory() -> TravelerPreferenceProfile:
    """
    Load traveler preference memory from a local JSON file.

    if no memory file exists, return an empty TracelerPreferenceProfile
    """
    if not MEMORY_FILE.exists():
        return TravelerPreferenceProfile()
    
    with MEMORY_FILE.open('r', encoding='utf-8') as f:
        data = json.load(f)

    return TravelerPreferenceProfile.model_validate(data)

def save_memory(profile: TravelerPreferenceProfile) -> None:
    """
    SAAVE TRAVELER PREFERENCE MEMORY TO A LOCAL JSON FILE
    """
    with MEMORY_FILE.open('w', encoding='utf-8') as f:
        json.dump(
            profile.model_dump(),
            f,
            ensure_ascii=False,
            indent=2
        )

def reset_memory() -> None:
    """
    Delete the memory file if it exists
    """
    if MEMORY_FILE.exists():
        MEMORY_FILE.unlink()