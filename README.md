# Agentic QA Service

A small **production-minded Agentic Question Answering service** that uses tools to answer user questions.

The agent analyzes a user query, decides which tools to call (e.g., weather API or web search), executes those tools, and returns a **grounded response with sources and structured metadata**.

This project demonstrates the architecture of modern **AI agents with tool usage**.

---

# Features

* Agent planner that selects tools based on query intent
* Tool execution layer with concurrency limits
* Two tools implemented:

  * Weather tool (dummy API)
  * Web search tool (DuckDuckGo Instant Answer API)
* Structured JSON responses
* Source attribution
* Latency tracking
* Simple in-memory caching
* Structured logging
* Async tool execution
* Test coverage
* Docker support

---

# Architecture

The system follows a **Planner → Executor architecture**.

```
User Query
   ↓
Planner
   ↓
Tool Calls
   ↓
Async Tool Execution
   ↓
Answer Composer
   ↓
Structured JSON Response
```

---

## Planner

The planner inspects the query and determines which tools to call.

### Example

**Query**

```
What is the weather in Karachi and what is python programming?
```

**Planner Output**

```
weather(city="karachi")
web_search("what is python programming")
```

---

# Tools

## Weather Tool

Returns weather information from a small internal dataset.

---

## Web Search Tool

Uses the DuckDuckGo Instant Answer API:

```
https://api.duckduckgo.com/?q={query}&format=json&no_html=1
```

---

# API Response Format

All responses follow a structured format:

```json
{
  "answer": "string",
  "sources": [
    {"name": "string", "url": "string"}
  ],
  "latency_ms": {
    "total": 123,
    "by_step": {}
  },
  "tokens": {
    "prompt": 0,
    "completion": 0
  }
}
```

---

# Running the Project

## 1. Clone the Repository

```bash
git clone https://github.com/yourusername/agentic-qa-service.git
cd agentic-qa-service
```

---

# Run Locally

## 1. Create Virtual Environment

```bash
python -m venv venv
```

### Activate

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

---

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Start the Server

```bash
uvicorn app.main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

Interactive API docs:

```
http://127.0.0.1:8000/docs
```

---

# Run With Docker

## Build Image

```bash
docker build -t agentic-qa .
```

## Run Container

```bash
docker run -p 8000:8000 agentic-qa
```

API will be available at:

```
http://localhost:8000
```

---

# One-Line Docker Run (Quick Demo)

```bash
docker build -t agentic-qa . && docker run -p 8000:8000 agentic-qa
```

---

# Running Tests

Run the test suite:

```bash
pytest -v
```

Example output:

```
tests/test_agent.py::test_agent_weather PASSED
tests/test_agent.py::test_agent_search PASSED
tests/test_agent.py::test_agent_multi_tool PASSED
tests/test_agent.py::test_agent_response_structure PASSED
tests/test_agent.py::test_agent_cache PASSED
```

---

# Example Queries

## Weather

```
http://127.0.0.1:8000/ask?q=weather%20in%20karachi
```

---

## Web Search

```
http://127.0.0.1:8000/ask?q=what%20is%20artificial%20intelligence
```

---

## Multi-tool Query

```
http://127.0.0.1:8000/ask?q=what%20is%20the%20weather%20in%20karachi%20and%20what%20is%20python%20programming
```

---

# Example Response

```json
{
  "answer": "I used the following tools to answer the question: weather, web_search. The weather in karachi is Sunny, 32°C. Python is a high-level programming language used for general-purpose programming.",
  "sources": [
    {"name": "WeatherService", "url": "internal"},
    {"name": "DuckDuckGo", "url": "https://en.wikipedia.org/wiki/Python_(programming_language)"}
  ],
  "latency_ms": {
    "total": 210
  },
  "tokens": {
    "prompt": 0,
    "completion": 0
  }
}
```

---

# Design Notes

The planner is **rule-based for simplicity and determinism**.

In production systems, the planner could be replaced by an **LLM-based tool planner using structured function calls**.

The architecture already supports that upgrade without major changes.

---

# Future Improvements

Possible production improvements:

* Replace rule-based planner with **LLM tool selection**
* Add **Redis caching**
* Add **observability with OpenTelemetry**
* Add **retry/backoff strategy for APIs**
* Add **evaluation framework for agent performance**
