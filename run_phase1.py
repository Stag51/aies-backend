from app.agents.graph import build_graph
import uuid

graph = build_graph()

initial_state = {
    "query": "Latest military drone swarm technologies",
    "research": [],
    "critic_feedback": None,
    "final_report": None,
    "iteration": 0,
    "logs": [],
}

result = graph.invoke(
    initial_state,
    config={
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }
)
print(result["final_report"])
print(result["lots"])