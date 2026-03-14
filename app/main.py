from fastapi import FastAPI
from .agent import Agent

app = FastAPI(title="Agentic QA Service")

agent = Agent()


@app.get("/ask")
async def ask(q: str):

    return await agent.run(q)