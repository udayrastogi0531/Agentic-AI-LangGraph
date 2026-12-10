# LANGGRAPH-CHATBOT (Groq + Styled Streamlit UI)

Uday's Groq (`llama-3.3-70b-versatile`) adaptation of the Streamlit chatbot series with custom gradient CSS styling.

## Files Included

- Backends (Groq): `langgraph_backend.py`, `langgraph_database_backend.py`, `langgraph_tool_backend.py`
- Styled Frontends: `streamlit_frontend.py`, `streamlit_frontend_streaming.py`, `streamlit_frontend_threading.py`, `streamlit_frontend_database.py`

## Run Locally (Windows PowerShell)

```powershell
# Uses GROQ_API_KEY from .env (or parent .env)
streamlit run streamlit_frontend_database.py
```

For the tool-status, MCP, and RAG frontends, see [`../Chatbot-in-langgraph/`](../Chatbot-in-langgraph/) (shared identical frontends).
