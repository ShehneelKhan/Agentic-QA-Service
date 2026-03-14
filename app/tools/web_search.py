import httpx
import asyncio
from urllib.parse import quote

from app.schemas import ToolResponse, ToolSource

URL = "https://api.duckduckgo.com/"


async def web_search(query: str):

    params = {
        "q": query,
        "format": "json",
        "no_html": 1
    }

    async with httpx.AsyncClient(timeout=10) as client:

        for _ in range(2):

            try:
                r = await client.get(URL, params=params)
                data = r.json()

                result = data.get("AbstractText")
                url = data.get("AbstractURL")

                # fallback to related topics
                if not result and data.get("RelatedTopics"):
                    topic = data["RelatedTopics"][0]
                    result = topic.get("Text")
                    url = topic.get("FirstURL")

                # final fallback → provide search link
                if not result:
                    result = f"No direct answer found. See search results for: {query}"
                    url = f"https://duckduckgo.com/?q={quote(query)}"

                return ToolResponse(
                    result=result,
                    source=ToolSource(
                        name="DuckDuckGo",
                        url=url
                    )
                ).dict()

            except Exception:
                await asyncio.sleep(1)

    return ToolResponse(
        result="Search failed",
        source=ToolSource(name="DuckDuckGo", url="")
    ).dict()