import uuid
import asyncio
import json
from fastapi import APIRouter
from pydantic import BaseModel
from sse_starlette.sse import EventSourceResponse

from app.agents.graph import build_graph

router = APIRouter()
graph = build_graph()


class RunRequest(BaseModel):
    query: str


@router.post("/run")
async def run_agent(req: RunRequest):
    thread_id = str(uuid.uuid4())

    state = {
        "query": req.query,
        "research": [],
        "critic_feedback": None,
        "final_report": None,
        "iteration": 0,
        "logs": [],
    }

    result = await asyncio.to_thread(
        graph.invoke,
        state,
        {
            "configurable": {
                "thread_id": thread_id
            }
        }
    )

    return {
        "thread_id": thread_id,
        "final_report": result["final_report"],
        "logs": result["logs"],
    }


@router.get("/stream")
async def stream_agent(query: str):
    async def event_generator():
        thread_id = str(uuid.uuid4())

        state = {
            "query": query,
            "research": [],
            "critic_feedback": None,
            "final_report": None,
            "iteration": 0,
            "logs": [],
        }

        for event in graph.stream(
            state,
            config={
                "configurable": {
                    "thread_id": thread_id
                }
            }
        ):
            yield {
                "event": "update",
                "data": json.dumps(event),
            }

    return EventSourceResponse(event_generator())
