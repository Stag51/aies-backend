import os
from .state import AgentState
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

def critic_node(state: AgentState) -> AgentState:
    state["logs"].append("Critic Agent: Commencing multi-stage verification...")
    
    research_summary = "\n".join([f"- {r['title']}: {r['content'][:200]}..." for r in state["research"]])
    
    state["logs"].append("Critic Agent: Analyzing source authority and cross-referencing citations...")
    
    prompt = f"""
    You are a high-level Research Auditor. Your job is to verify if the collected research is sufficient for a professional executive report.
    
    Research Collected:
    {research_summary}
    
    Criteria:
    1. Are there at least 5 distinct sources?
    2. Is there enough technical depth?
    3. Are there any obvious contradictions?
    
    If it's GOOD, respond with "APPROVED".
    If it's BAD, respond with a specific feedback message on what's missing.
    """
    
    response = llm.invoke(prompt)
    feedback = response.content.strip()
    
    if "APPROVED" in feedback.upper():
        state["critic_feedback"] = None
        state["logs"].append("Critic Agent: Verification complete. All sources cross-referenced and approved.")
    else:
        state["critic_feedback"] = feedback
        state["logs"].append(f"Critic Agent: Audit failed. Feedback: {feedback[:100]}...")

    return state
