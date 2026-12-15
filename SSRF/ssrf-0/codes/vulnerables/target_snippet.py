import httpx


async def fetch_url(url: str) -> tuple[int, str]:
    """
    VULNERABLE IMPLEMENTATION:
    Sends the server-side request to any user-provided URL.
    """
    async with httpx.AsyncClient(follow_redirects=False, timeout=3.0) as client:
        response = await client.get(url)
    return response.status_code, response.text
