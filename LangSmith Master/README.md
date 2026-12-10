# LangSmith Master: LangChain, LangGraph & Groq Observability

Reference scripts showing how to trace, tag, cache, and debug LLM chains, RAG pipelines, ReAct agents, and parallel LangGraph workflows using **LangSmith** and **Groq** (`qwen/qwen3.8-27b` and `openai/gpt-oss-120b`) with local HuggingFace embeddings.

## Execution Sequence

| Script | Pattern | Key LangSmith Feature |
|---|---|---|
| [`1_simple_llm_call.py`](1_simple_llm_call.py) | Basic LCEL prompt -> Groq -> parser | Automatic root trace |
| [`2_sequential_chain.py`](2_sequential_chain.py) | Two-step report + summary chain | `LANGCHAIN_PROJECT`, `run_name`, `tags`, `metadata` |
| [`3_rag_v1.py`](3_rag_v1.py) | Baseline PDF RAG | Untraced helper functions vs LCEL chain |
| [`3_rag_v2.py`](3_rag_v2.py) | `@traceable` RAG | Custom spans for `load_pdf`, `split_documents`, `build_vectorstore` |
| [`3_rag_v3.py`](3_rag_v3.py) | Unified root span RAG | `@traceable(name="rag_pipeline")` wrapping indexing + QA |
| [`3_rag_v4.py`](3_rag_v4.py) | Cached FAISS RAG | SHA-256 PDF+config fingerprint saved under `.indices/` |
| [`4_agent.py`](4_agent.py) | ReAct agent | `create_react_agent` + DuckDuckGo + Weatherstack (`WEATHERSTACK_API_KEY`) |
| [`5_langgraph.py`](5_langgraph.py) | Parallel UPSC essay graph | `@traceable` per node + `operator.add` + `workflow.invoke(..., config=...)` |
| [`sitecustomize.py`](sitecustomize.py) | Runtime compatibility shim | Maps `llama-3.3-70b-versatile` -> `qwen/qwen3.8-27b` & Open-Meteo fallback |
| [`smoke_test.py`](smoke_test.py) | Verification suite | Checks imports, env keys, FAISS retrieval, LangSmith API, and syntax |

## External PDF Requirement (`3_rag_v1.py`–`3_rag_v4.py`)

The four RAG scripts expect `islr.pdf` (*An Introduction to Statistical Learning*) in this directory (`LangSmith Master/islr.pdf`). Because it is an external copyrighted textbook, it is excluded from Git. Download `islr.pdf` locally into this folder before running `3_rag_v*.py`.

## Run Locally (Windows PowerShell)

```powershell
# From repo root with .venv active
cd "LangSmith Master"
pip install -r requirements.txt
python 1_simple_llm_call.py
python 5_langgraph.py
python smoke_test.py
```

## Required Environment Variables

- `GROQ_API_KEY` — required by all scripts
- `LANGCHAIN_TRACING_V2=true`, `LANGCHAIN_ENDPOINT=https://api.smith.langchain.com`, `LANGCHAIN_API_KEY`, `LANGCHAIN_PROJECT` — for LangSmith trace upload
- `WEATHERSTACK_API_KEY` — optional for `4_agent.py` (with `sitecustomize.py` falling back to Open-Meteo if Weatherstack returns an error)
