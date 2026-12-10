# Chatbot in LangGraph (Streamlit + SQLite + Tools + MCP + RAG)

Multi-file full-stack chatbot progression pairing LangGraph backends (`*backend.py`) with Streamlit UIs (`streamlit_*.py`).

## Entry Points & Progression

| Stage | Backend | Frontend | Key Feature |
|---|---|---|---|
| 1. Basic | `langgraph_backend.py` | `streamlit_frontend.py` | `InMemorySaver` checkpointer |
| 2. Streaming | `langgraph_backend.py` | `streamlit_frontend_streaming.py` | `chatbot.stream(..., stream_mode="messages")` |
| 3. Threading | `langgraph_backend.py` | `streamlit_frontend_threading.py` | Sidebar thread switching (`st.session_state["chat_threads"]`) |
| 4. SQLite Persistence | `langgraph_database_backend.py` | `streamlit_frontend_database.py` | `SqliteSaver` (`chatbot.db`) + `retrieve_all_threads()` |
| 5. Tools | `langgraph_tool_backend.py` | `streamlit_frontend_tool.py` | DuckDuckGo, calculator, Alpha Vantage + `st.status` tool indicator |
| 6. Async MCP | `langgraph_mcp_backend.py` | `streamlit_frontend_mcp.py` | Background `asyncio` loop thread + `MultiServerMCPClient` |
| 7. PDF RAG | `langraph_rag_backend.py` | `streamlit_rag_frontend.py` | Sidebar PDF upload -> per-thread FAISS retriever + `rag_tool` |

## Run Locally (Windows PowerShell)

```powershell
pip install -r requirements.txt
streamlit run streamlit_frontend_database.py
```

- **Providers:** OpenAI (`OPENAI_API_KEY` in `.env` for LLM + `text-embedding-3-small` in RAG). Optional `ALPHAVANTAGE_API_KEY` for stock quotes.
- **Note on MCP backend:** Update the local MCP server path inside `langgraph_mcp_backend.py` if running the stdio `arith` server locally.
- **Groq & LangSmith variants:** See [`../LANGGRAPH-CHATBOT/`](../LANGGRAPH-CHATBOT/) and [`../Observability In Lngrph/`](../Observability%20In%20Lngrph/).
