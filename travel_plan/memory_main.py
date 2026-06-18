"""
Test entrypoint for Step 11: Memory.
"""

from travel_plan.memory_store import (
    load_memory,
    save_memory,
    reset_memory,
)
from travel_plan.memory_manager import update_memory_from_trip_profile
from travel_plan.schemas import TripProfile


def main():
    # Optional: reset for clean testing
    reset_memory()

    memory = load_memory()

    print("\n===== INITIAL MEMORY =====\n")
    print(memory.model_dump_json(indent=2))

    trip_profile = TripProfile(
        destination="Jinan",
        duration_days=7,
        budget_level="luxury",
        travel_style="balanced",
        walking_tolerance="high",
        interests=[
            "architecture",
            "art",
            "shopping",
            "local food",
        ],
        food_preferences=[
            "seafood",
            "Shandong cuisine",
        ],
        constraints=[
            "avoid too much crowd",
        ],
    )

    updated_memory = update_memory_from_trip_profile(
        memory=memory,
        trip_profile=trip_profile,
    )

    save_memory(updated_memory)

    reloaded_memory = load_memory()

    print("\n===== UPDATED MEMORY =====\n")
    print(reloaded_memory.model_dump_json(indent=2))


if __name__ == "__main__":
    main()