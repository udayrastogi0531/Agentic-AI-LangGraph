# Self-RAG Step-by-Step (Groq + Local HuggingFace Embeddings)

Eight-notebook progression building a Self-Reflective RAG agent with LangGraph, `ChatGroq(model="llama-3.3-70b-versatile")`, local `HuggingFaceEmbeddings("sentence-transformers/all-MiniLM-L6-v2")`, FAISS, and the three included synthetic NexaAI PDFs under [`documents/`](documents/).

## Progression

| Notebook | New Self-RAG Capability |
|---|---|
| [`self_rag_step1.ipynb`](self_rag_step1.ipynb) | Adaptive retrieval gate (`decide_retrieval`: `generate_direct` vs `retrieve`) |
| [`self_rag_step2.ipynb`](self_rag_step2.ipynb) | Document relevance filter (`is_relevant` filtering `docs` -> `relevant_docs`) |
| [`self_rag_step3.ipynb`](self_rag_step3.ipynb) | Grounded generation (`generate_from_context`) vs `no_relevant_docs` fallback |
| [`self_rag_step4.ipynb`](self_rag_step4.ipynb) | Grounding / hallucination verifier (`is_sup`: `fully_supported` / `partially_supported` / `no_support`) |
| [`self_rag_step5.ipynb`](self_rag_step5.ipynb) | Self-correction loop (`revise_answer` -> `is_sup` until supported or `max_retries`) |
| [`self_rag_step6.ipynb`](self_rag_step6.ipynb) | Answer utility check (`is_use`: `useful` vs `not_useful`) |
| [`self_rag_step7.ipynb`](self_rag_step7.ipynb) | Query rewrite retry loop (`rewrite_question` -> `retrieve` when `not_useful`) |
| [`self_rag_web.ipynb`](self_rag_web.ipynb) | Tavily web search fallback (`rewrite_query` -> `web_search` -> `is_relevant` loop) |

## Important Note on `self_rag_step1.ipynb`

In `self_rag_step1.ipynb`, the retrieval branch has a temporary terminal edge:
`g.add_edge("retrieve", END)`.
When a question like `"Who is the CEO Of Nexa AI"` triggers `need_retrieval = True`, the graph fetches 4 chunks into `result["docs"]` and ends **before** any context-generation node exists, so `result["answer"]` remains `""` (blank). Inspect `result["need_retrieval"]` and `result["docs"]` directly to verify retrieval at Step 1; context-based generation is added in Step 3.

## Requirements

- `GROQ_API_KEY` in `.env` (all notebooks).
- `TAVILY_API_KEY` in `.env` (`self_rag_web.ipynb` only).
- Sample PDFs (`Company_Policies.pdf`, `Company_Profile.pdf`, `Product_and_Pricing.pdf`) are already included in `documents/`.
