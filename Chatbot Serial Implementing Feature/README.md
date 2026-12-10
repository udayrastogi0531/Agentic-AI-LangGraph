# Chatbot Serial Implementing Feature

Incremental feature progression from an in-memory chatbot to persistence, RAG tools, and Human-in-the-Loop approvals.

## Learning Sequence

| Step | File | Provider | What It Adds |
|---|---|---|---|
| 9 | [`9_basic_chatbot.ipynb`](9_basic_chatbot.ipynb) | Groq (`openai/gpt-oss-120b`) | `ChatState` with `add_messages` reducer and `InMemorySaver` |
| 10 | [`10_persistence.ipynb`](10_persistence.ipynb) | Groq (`llama-3.1-8b-instant`) | `get_state`, `get_state_history`, replay, and `update_state` time-travel |
| 11 | [`../11_tools.ipynb`](../11_tools.ipynb) | Groq (`openai/gpt-oss-120b`) | `ToolNode` + `tools_condition` (DuckDuckGo, calculator, Alpha Vantage) |
| 12 | [`../Langgraph-Tutorials/12_mcp.py`](../Langgraph-Tutorials/12_mcp.py) / [`../mcp-client-langgraph/chatbot_mcp.py`](../mcp-client-langgraph/chatbot_mcp.py) | OpenAI / Groq | `MultiServerMCPClient` stdio + HTTP tools |
| 13 | [`13_rag.ipynb`](13_rag.ipynb) | OpenAI (`gpt-4o-mini` + `OpenAIEmbeddings`) | PDF chunking into FAISS wrapped as `@tool def rag_tool` |
| 14 | [`14_hitl.ipynb`](14_hitl.ipynb) | OpenAI (`gpt-4.1-mini`) | `interrupt()` + `Command(resume=...)` purchase approval gate |

## External PDF Requirement (`13_rag.ipynb`)

`13_rag.ipynb` loads `intro-to-ml.pdf` (*Introduction to Machine Learning with Python*, Andreas C. Müller & Sarah Guido). Because it is a copyrighted textbook, it is not committed to Git. Place `intro-to-ml.pdf` inside this folder before executing `13_rag.ipynb`.
