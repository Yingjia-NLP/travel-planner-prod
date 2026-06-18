"""
Image provider for travel HTML product.

Fetches real image URLs from Wikipedia REST API.
"""

import requests
from urllib.parse import quote


def get_wikipedia_image_url(place_name: str) -> str | None:
    """
    Get a real thumbnail image URL from Wikipedia page summary API.
    """

    title = quote(place_name.replace(" ", "_"))

    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{title}"

    try:
        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "travel-plan-demo/1.0"
            },
        )

        if response.status_code != 200:
            return None

        data = response.json()

        thumbnail = data.get("thumbnail")

        if not thumbnail:
            return None

        return thumbnail.get("source")

    except Exception:
        return None