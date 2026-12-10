# Sequential Workflows (Groq Adapted)

Progression from environment smoke test to multi-step LLM prompt chaining using `StateGraph`.

## Execution Order

1. `0_test_installation.ipynb` — Verifies `langgraph.graph.StateGraph` import.
2. `1_bmi_workflow.ipynb` — Pure Python deterministic `BMIState` update (`calculate_bmi` -> `label_bmi`) with Hinglish partial-state notes.
3. `2_simple_llm_workflow.ipynb` — Single-node `llm_qa` workflow using `ChatGroq(model="llama-3.1-8b-instant")` plus token streaming test.
4. `3_prompt_chaining.ipynb` — Multi-step `create_outline` -> `create_blog` -> `evaluate_blog` pipeline adding a `rating` field to `BlogState`.

## Environment & Run

- **Provider:** Groq (`GROQ_API_KEY` in root `.env`) for notebooks `2` and `3`; none required for `0` and `1`.
- **OpenAI reference originals:** See [`Langgraph-Tutorials/`](../Langgraph-Tutorials/).
