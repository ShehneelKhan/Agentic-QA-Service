import re
from .schemas import Plan, ToolCall


def plan_tools(query: str):

    query_lower = query.lower()
    tools = []

    # Split multiple questions
    parts = [p.strip() for p in re.split(r"\band\b", query_lower)]

    for part in parts:

        # Weather detection
        if "weather" in part:

            match = re.search(r"weather in ([a-zA-Z\s]+)", part)

            if match:
                city = match.group(1).strip()
            else:
                city = "unknown"

            tools.append(
                ToolCall(
                    name="weather",
                    input={"city": city}
                )
            )

        # Web search detection
        elif "who" in part or "what" in part or "search" in part:

            tools.append(
                ToolCall(
                    name="web_search",
                    input={"query": part}
                )
            )

    return Plan(tools=tools)