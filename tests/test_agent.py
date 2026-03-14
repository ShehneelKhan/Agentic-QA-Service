import pytest
from app.agent import Agent


@pytest.mark.asyncio
async def test_agent_weather():

    agent = Agent()

    result = await agent.run("weather in karachi")

    assert "weather" in result["answer"].lower()
    assert "karachi" in result["answer"].lower()


@pytest.mark.asyncio
async def test_agent_search():

    agent = Agent()

    result = await agent.run("what is artificial intelligence")

    assert "answer" in result
    assert len(result["sources"]) > 0


@pytest.mark.asyncio
async def test_agent_multi_tool():

    agent = Agent()

    result = await agent.run(
        "what is the weather in karachi and what is python programming"
    )

    assert "karachi" in result["answer"].lower()
    assert len(result["sources"]) >= 1


@pytest.mark.asyncio
async def test_agent_response_structure():

    agent = Agent()

    result = await agent.run("weather in karachi")

    assert "answer" in result
    assert "sources" in result
    assert "latency_ms" in result
    assert "tokens" in result


@pytest.mark.asyncio
async def test_agent_cache():

    agent = Agent()

    first = await agent.run("weather in karachi")
    second = await agent.run("weather in karachi")

    # cached response should match
    assert first["answer"] == second["answer"]