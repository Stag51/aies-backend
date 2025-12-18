import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from .state import AgentState

load_dotenv()
llm = ChatGoogleGenerativeAI(
    model = "models/gemini-2.5-flash-lite", # Requested model
    google_api_key = os.getenv("GOOGLE_API_KEY"),
    temperature = 0.3,
)

def writer_node(state: AgentState) -> AgentState:
    state["logs"].append("Writer Agent: Initiating evidence synthesis for exhaustive executive delivery...")
    
    # Sort and filter research for the writer
    # Limit to top 15 results to stay within token limits while maintaining quality
    top_research = sorted(state["research"], key=lambda x: x.get('score') or 0, reverse=True)[:15]
    
    research_entries = []
    for r in top_research:
        # Truncate content per source to avoid exceeding input token limits
        content = r['content'][:1500] if r['content'] else "" 
        research_entries.append(f"SOURCE: {r['title']}\nURL: {r['url']}\nCONTENT: {content}\n")
    
    research_context = "\n---\n".join(research_entries)

    state["logs"].append(f"Writer Agent: Processing optimized intelligence vectors into high-density report...")
    
    prompt = f"""
    You are an Expert Market Intelligence Analyst. Your task is to write an exhaustive, high-precision Executive Research Report.
    The report MUST be long-form, detailed, and professional. 
    
    STRUCTURE:
    1. TITLE: Professional and descriptive.
    2. EXECUTIVE SUMMARY: High-level overview of findings.
    3. DETAILED MARKET LANDSCAPE: Deep dive into the industry context.
    4. STRATEGIC FINDINGS & ANALYSIS: Detailed subsections with verbose analysis.
    5. COMPETITIVE INSIGHTS & BENCHMARKING: Compare entities/trends using the data.
    6. RISKS, CHALLENGES & OPPORTUNITIES.
    7. CONCLUSION & STRATEGIC RECOMMENDATIONS.
    8. REFERENCES: Clickable links.

    Citations:
    - You MUST use [1], [2], [3] style citations for every factual claim.
    
    RESEARCH DATA:
    {research_context}
    
    Write the MOST detailed and comprehensive report possible based on this data. Expand on every insight.
    """
    
    response = llm.invoke(prompt)
    state["final_report"] = response.content
    state["logs"].append("Writer Agent: Comprehensive report finalized. Synthesis complete.")

    return state
