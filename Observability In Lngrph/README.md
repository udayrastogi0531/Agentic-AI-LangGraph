# Observability in LangGraph (LangSmith + Groq Backends)

LangSmith-ready Groq (`openai/gpt-oss-120b`) chatbot backends hardened with `DuckDuckGoSearchAPIWrapper`, typed `RunnableConfig` in `langraph_rag_backend.py`, and guarded `checkpointer.list(None)` thread enumeration.

## Run with LangSmith Tracing (Windows PowerShell)

Set in root `.env`:
```env
GROQ_API_KEY=your_groq_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_ENDPOINT=https://api.smith.langchain.com
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_PROJECT=langgraph-observability
```

Launch a shared Streamlit UI from [`../Chatbot-in-langgraph/`](../Chatbot-in-langgraph/) while keeping this folder's backends first on `PYTHONPATH`:

```powershell
$env:PYTHONPATH = "$PWD"
streamlit run ..\Chatbot-in-langgraph\streamlit_frontend_tool.py
```

- `langraph_rag_backend.py` still uses `ChatOpenAI` + `OpenAIEmbeddings` (`OPENAI_API_KEY`), while the other four backends use `ChatGroq` (`GROQ_API_KEY`).
- `ALPHAVANTAGE_API_KEY` is read from the environment if stock price lookups are invoked.
