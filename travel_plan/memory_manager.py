"""
Memory manager for updating traveler preference memory.
"""

from travel_plan.schemas import (
    TripProfile,
    TravelerPreferenceProfile,
)


def _merge_unique(existing: list[str], new_items: list[str]) -> list[str]:
    """
    Merge two string lists while preserving order and avoiding duplicates.
    """

    merged = list(existing)

    for item in new_items:
        normalized = item.strip()

        if not normalized:
            continue

        if normalized not in merged:
            merged.append(normalized)

    return merged


def update_memory_from_trip_profile(
    memory: TravelerPreferenceProfile,
    trip_profile: TripProfile,
) -> TravelerPreferenceProfile:
    """
    Update long-term traveler preferences from a TripProfile.

    Only stable preferences should be saved.
    One-time trip details such as destination and dates should not be saved.
    """

    preferred_budget_levels = list(memory.preferred_budget_levels)

    if trip_profile.budget_level not in preferred_budget_levels:
        preferred_budget_levels.append(trip_profile.budget_level)

    preferred_travel_styles = list(memory.preferred_travel_styles)

    if trip_profile.travel_style not in preferred_travel_styles:
        preferred_travel_styles.append(trip_profile.travel_style)

    preferred_walking_tolerance = (
        trip_profile.walking_tolerance
        or memory.preferred_walking_tolerance
    )

    preferred_interests = _merge_unique(
        memory.preferred_interests,
        trip_profile.interests,
    )

    preferred_foods = _merge_unique(
        memory.preferred_foods,
        trip_profile.food_preferences,
    )

    avoidances = _merge_unique(
        memory.avoidances,
        trip_profile.constraints,
    )

    return TravelerPreferenceProfile(
        preferred_budget_levels=preferred_budget_levels,
        preferred_travel_styles=preferred_travel_styles,
        preferred_walking_tolerance=preferred_walking_tolerance,
        preferred_interests=preferred_interests,
        preferred_foods=preferred_foods,
        hotel_preferences=memory.hotel_preferences,
        transport_preferences=memory.transport_preferences,
        avoidances=avoidances,
        notes=memory.notes,
    )