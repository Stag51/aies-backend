---
title: AEIS Executive Researcher
emoji: 🚀
colorFrom: blue
colorTo: purple
sdk: docker
app_port: 7860
pinned: false
---

# AEIS Executive Researcher • Backend

This is the agentic heart of the AEIS Executive Researcher. It uses **FastAPI** to serve the research API and **LangGraph** to orchestrate the multi-agent research workflow.

## 🧠 Core Architecture
The backend is structured as a state-based graph with three specialized agents:
1.  **Researcher**: Scans the live web (Tavily/DuckDuckGo) for raw intelligence.
2.  **Critic**: Audits the research for technical depth and citation accuracy.
3.  **Writer**: Synthesizes the verified data into an executive markdown report.

## 🛠️ Tech Stack
- **Framework**: FastAPI
- **Orchestration**: LangGraph
- **LLMs**: Gemini 2.0/2.5 & Llama 3.3 (via Groq)
- **Search**: Tavily & DuckDuckGo Search
- **Database**: Qdrant (Vector storage)
- **Observability**: LangSmith

## 🚀 Running Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the server:
   ```bash
   uvicorn main:app --reload --port 7860
   ```

## 🐳 Docker
Build and run via the root `docker-compose.yml` or the local `Dockerfile`.
