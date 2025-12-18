from typing import TypedDict, List, Optional

class ResearchResult(TypedDict):
    title :str
    url: str
    content: str
    score: Optional[float]

class AgentState(TypedDict):
    query: str
    research: List[ResearchResult]
    critic_feedback: Optional[str]
    final_report: Optional[str]
    iteration: int
    logs: List[str]

