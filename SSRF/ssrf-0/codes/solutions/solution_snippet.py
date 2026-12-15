from urllib.parse import urlparse

import httpx

ALLOWED_HOSTS = {"public-api.example"}


async def fetch_url(url: str) -> tuple[int, str]:
    """SECURE IMPLEMENTATION: Fetch only explicit public destinations."""
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
        raise ValueError("Destination is not allowed.")

    async with httpx.AsyncClient(follow_redirects=False, timeout=3.0) as client:
        response = await client.get(url)
    return response.status_code, response.text
