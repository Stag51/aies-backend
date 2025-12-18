from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from .state import AgentState
from .researcher import researcher_node
from .critics import critic_node
from .writer import writer_node
from .router import route_after_critic

def build_graph():
    builder = StateGraph(AgentState)
    
    builder.add_node("researcher", researcher_node)
    builder.add_node("critic", critic_node)
    builder.add_node("writer", writer_node)

    builder.set_entry_point("researcher")

    builder.add_edge("researcher", "critic")
    builder.add_conditional_edges(
        "critic",
        route_after_critic,
        {
            "researcher": "researcher",
            "writer": "writer"
        },
    )

    builder.add_edge("writer", END)

    return builder.compile(checkpointer=MemorySaver())