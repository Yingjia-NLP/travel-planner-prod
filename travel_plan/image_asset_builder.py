"""
Build verified image assets for a FullItinerary.
"""

from travel_plan.image_provider import get_wikipedia_image_url
from travel_plan.schemas import FullItinerary


def build_image_assets(
    itinerary: FullItinerary,
) -> dict[str, str]:
    """
    Build a mapping:
    place/activity name -> verified image URL
    """

    image_assets: dict[str, str] = {}

    candidates: set[str] = set()

    for day in itinerary.days:
        for block in day.morning + day.afternoon + day.evening:
            if block.title:
                candidates.add(block.title)

            if block.location:
                candidates.add(block.location)

    for name in candidates:
        image_url = get_wikipedia_image_url(name)

        if image_url:
            image_assets[name] = image_url

    return image_assets