import time
import asyncio
import re

from .planner import plan_tools
from .tools.web_search import web_search
from .tools.weather import get_weather
from .logger import log_event
from .cache import get_cached, set_cache


TOOL_LIMIT = asyncio.Semaphore(3)


async def run_tool(tool_func, *args):

    async with TOOL_LIMIT:
        return await tool_func(*args)


def clean_city(city: str):
    """
    Remove punctuation from city names like:
    'Karachi?' -> 'karachi'
    """
    city = re.sub(r"[^\w\s]", "", city)
    return city.lower()


class Agent:

    async def run(self, query: str):

        cached = get_cached(query)

        if cached:
            return cached

        start = time.time()

        log_event("query_received", {"query": query})

        plan = plan_tools(query)

        log_event("plan_created", plan.dict())

        tasks = []
        sources = []
        answers = []

        for call in plan.tools:

            if call.name == "web_search":
                tasks.append(run_tool(web_search, call.input["query"]))

            elif call.name == "weather":

                city = clean_city(call.input["city"])

                tasks.append(run_tool(get_weather, city))

        results = await asyncio.gather(*tasks)

        for r in results:
            answers.append(r["result"])
            sources.append(r["source"])

        tool_names = [t.name for t in plan.tools]

        reasoning = f"I used the following tools to answer the question: {', '.join(tool_names)}."

        final_answer = reasoning + " " + " ".join(answers)

        latency = round((time.time() - start) * 1000, 2)

        response = {
            "answer": final_answer,
            "sources": sources,
            "latency_ms": {
                "total": latency,
                "by_step": {}
            },
            "tokens": {
                "prompt": 0,
                "completion": 0
            }
        }

        set_cache(query, response)

        log_event("response_generated", response)

        return response