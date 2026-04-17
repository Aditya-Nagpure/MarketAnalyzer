import json
import asyncio
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from workflow import app_graph

load_dotenv()

app = FastAPI(title="Market Intelligence System")


class ResearchRequest(BaseModel):
    topic: str


@app.post("/research")
async def run_research(request: ResearchRequest):
    """
    Runs the full multi-agent pipeline and streams logs in real-time.
    Uses Server-Sent Events (SSE) so the client sees progress as it happens.
    """
    initial_state = {
        "topic": request.topic,
        "research": "",
        "analysis": "",
        "report": "",
        "logs": [],
    }

    async def event_stream():
        # stream_mode="updates" yields state after each node completes
        for step in app_graph.stream(initial_state, stream_mode="updates"):
            node_name = list(step.keys())[0]
            node_state = step[node_name]

            # Send each new log line as an SSE event
            for log in node_state.get("logs", []):
                event = {"type": "log", "message": log}
                yield f"data: {json.dumps(event)}\n\n"
                await asyncio.sleep(0)  # yield control to event loop

            # When the report node finishes, send the final report
            if node_name == "report" and node_state.get("report"):
                event = {"type": "report", "content": node_state["report"]}
                yield f"data: {json.dumps(event)}\n\n"

        yield "data: {\"type\": \"done\"}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")


@app.get("/health")
def health():
    return {"status": "ok"}
