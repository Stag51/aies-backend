import os
from typing import List
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from duckduckgo_search import DDGS
from tavily import TavilyClient

from .state import AgentState, ResearchResult

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.2
)

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def _generate_search_plan(query: str) -> list[str]:
    response = llm.invoke(
        f"""
        Decompose the following query into 3-5 precise web search tasks.
        Return ONLY bulley points.
        
        Query: {query}
        """
    )
    return[
        line.strip("- ").strip()
        for line in response.content.split("\n")
        if line.strip()
    ]

def researcher_node(state: AgentState) -> AgentState:
    query = state["query"]
    state["logs"].append("Researcher Agent: Decomposing objective into high-precision search kernels...")

    search_tasks = _generate_search_plan(query)
    state["logs"].append(f"Researcher Agent: Identified {len(search_tasks)} critical data points for investigation.")
    
    results: List[ResearchResult] = []

    # Tavily Search
    for i, task in enumerate(search_tasks):
        state["logs"].append(f"Researcher Agent: Executing deep-web scan for task {i+1}...")
        response = tavily.search(task, max_results=6) # Reduced from 10 to stay within token limits
        for r in response.get("results", []):
            results.append({
                "title" : r["title"],
                "url" : r["url"],
                "content" : r["content"],
                "score": r.get("score"),
            })

    # DuckDuckGo fallback enrichement
    state["logs"].append("Researcher Agent: Performing supplementary index validation via DuckDuckGo...")
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=3): # Reduced from 5
            results.append({
                "title": r["title"],
                "url": r["href"],
                "content": r["body"],
                "score": None
            })
    
    state["research"] = results
    state["iteration"] += 1
    state["logs"].append(f"Researcher Agent: Data acquisition complete. {len(results)} verified sources ingested.")

    return state