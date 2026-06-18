from travel_plan.schemas import TripProfile


def survey_to_trip_profile(survey_data: dict) -> TripProfile:
    constraints = []

    raw_constraints = survey_data.get("constraints", "").strip()
    if raw_constraints:
        constraints.append(raw_constraints)

    return TripProfile(
        destination=survey_data["destination"],
        duration_days=int(survey_data["duration_days"]),
        budget_level=survey_data["budget_level"],
        travel_style=survey_data["travel_style"],
        walking_tolerance=survey_data["walking_tolerance"],
        interests=survey_data["interests"],
        food_preferences=survey_data["food_preferences"],
        constraints=constraints,
    )