"""
Router dispatcher for mapping RouteDecision to workflow names.
"""

from travel_plan.schemas import RouteDecision

def route_to_workflow(route_decision: RouteDecision) -> str:
    """
    Map a RouteDecision to the correspoiding worklow name
    """
    route = route_decision.route
    route_mapping = {
        "full_trip_planning": "full_trip_planning_workflow",
        "destination_research_only": "destination_research_workflow",
        "itinerary_revision": "itinerary_revision_workflow",
        "hotel_research": "hotel_research_workflow",
        "restaurant_research": "restaurant_research_workflow",
        "transport_question": "transport_question_workflow",
        "weather_question": "weather_question_workflow",
        "general_travel_question": "general_travel_question_workflow",
    }
    return route_mapping.get(
        route,
        'general_travel_question_workflow'
    )