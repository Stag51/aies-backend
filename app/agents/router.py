from .state import AgentState

def route_after_critic(state: AgentState) -> str:
    if state["critic_feedback"] and state["iteration"] < 3:
        return "researcher"
    
    return "writer"

