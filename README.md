# Agentic AI Market Intelligence System

A multi-agent AI system that automates market research, analysis, and report generation using LangGraph and FastAPI.

## How It Works

A user submits a market topic. Three specialized AI agents run sequentially, each passing their output to the next via shared state:

```
User Request → [Research Agent] → [Analysis Agent] → [Report Agent] → Streamed Report
```

**Research Agent** — gathers market size, key players, and recent trends.  
**Analysis Agent** — identifies opportunities, risks, and competitive landscape.  
**Report Agent** — compiles a structured market intelligence report.

Progress logs stream back to the client in real-time via Server-Sent Events (SSE).

## Tech Stack

| Layer | Technology |
|---|---|
| Agent Orchestration | LangGraph |
| LLM | Groq (llama-3.1-8b-instant) |
| Backend API | FastAPI |
| Streaming | Server-Sent Events (SSE) |
| State / Memory | LangGraph shared state (TypedDict) |

## Project Structure

```
├── agents.py        # Research, Analysis, and Report agents
├── workflow.py      # LangGraph state machine (nodes + edges)
├── main.py          # FastAPI server with SSE streaming endpoint
├── test_client.py   # HTTP client to test the pipeline
├── requirements.txt
└── .env             # GROQ_API_KEY goes here
```

## Setup

```bash
# 1. Clone the repo and install dependencies
pip install -r requirements.txt

# 2. Add your Groq API key to .env
echo "GROQ_API_KEY=your_key_here" > .env

# 3. Start the server
uvicorn main:app --reload

# 4. In a separate terminal, run the test client
python test_client.py
```

## API

### `POST /research`

Runs the full agent pipeline and streams logs + final report.

**Request body:**
```json
{ "topic": "electric vehicles market in 2025" }
```

**Streamed SSE events:**
```
data: {"type": "log", "message": "Research Agent: Data gathered successfully."}
data: {"type": "log", "message": "Analysis Agent: Insights generated successfully."}
data: {"type": "log", "message": "Report Agent: Final report compiled."}
data: {"type": "report", "content": "...full report text..."}
data: {"type": "done"}
```

### `GET /health`

Returns `{"status": "ok"}`.

## Key Concepts (Interview Notes)

- **LangGraph** — builds the agent pipeline as a directed graph. Each node is a function (agent), edges define execution order.
- **Shared State** — a `TypedDict` dict passed through every node. Agents read inputs and write outputs to it, acting as workflow memory.
- **SSE Streaming** — FastAPI uses `StreamingResponse` with `stream_mode="updates"` from LangGraph to push log events to the client as each agent finishes.
