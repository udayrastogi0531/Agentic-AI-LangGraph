# Corrective RAG (CRAG) Step-by-Step

Six-notebook progression implementing Corrective Retrieval-Augmented Generation with LangGraph, OpenAI (`gpt-4o-mini` + `text-embedding-3-large`), FAISS, and Tavily web search fallback.

## Progression

1. [`1_basic_rag.ipynb`](1_basic_rag.ipynb) — Baseline `retrieve` -> `generate` graph over local PDFs.
2. [`2_retrieval_refinement.ipynb`](2_retrieval_refinement.ipynb) — Sentence-level decomposition + `KeepOrDrop` LLM filter before generation.
3. [`3_retrieval_evaluator.ipynb`](3_retrieval_evaluator.ipynb) — Per-chunk `DocEvalScore` grading into `CORRECT` / `INCORRECT` / `AMBIGUOUS`.
4. [`4_web_search_refinement.ipynb`](4_web_search_refinement.ipynb) — Routes `INCORRECT` verdicts to `TavilySearchResults` (`web_search`) -> `refine` -> `generate`.
5. [`5_query_rewrite.ipynb`](5_query_rewrite.ipynb) — Rewrites user queries (`rewrite_query`) into keyword web search queries before calling Tavily.
6. [`6_ambiguous.ipynb`](6_ambiguous.ipynb) — Merges `good_docs` + `web_docs` when verdict is `AMBIGUOUS`, unifying all three CRAG paths.

## Requirements

- **Environment variables:** `OPENAI_API_KEY` (all notebooks) and `TAVILY_API_KEY` (notebooks `4`–`6`).
- **Local PDFs:** Supply `book1.pdf`, `book2.pdf`, `book3.pdf` inside [`documents/`](documents/readme.md).
