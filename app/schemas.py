from pydantic import BaseModel
from typing import List, Dict


class ToolSource(BaseModel):
    name: str
    url: str


class ToolResponse(BaseModel):
    result: str
    source: ToolSource


class ToolCall(BaseModel):
    name: str
    input: Dict


class Plan(BaseModel):
    tools: List[ToolCall]


class Source(BaseModel):
    name: str
    url: str


class Latency(BaseModel):
    total: int
    by_step: Dict[str, int]


class Tokens(BaseModel):
    prompt: int
    completion: int


class AgentResponse(BaseModel):
    answer: str
    sources: List[Source]
    latency_ms: Latency
    tokens: Tokens