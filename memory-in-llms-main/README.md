# Short-Term & Long-Term Memory in LangGraph

Eight-notebook progression covering Short-Term Memory (STM) thread state management and Long-Term Memory (LTM) cross-thread semantic stores, preserved from the Nitish / CampusX memory tutorial series.

## Learning Sequence

### Short-Term Memory (STM)
1. `1_stm.ipynb` — Stateless vs `InMemorySaver` thread-scoped conversation state.
2. `2_stm_persistence.ipynb` — Durable `PostgresSaver` checkpoints across sessions.
3. `3_stm_trimming.ipynb` — Token-budget `trim_messages` before LLM calls.
4. `4_stm_deletion.ipynb` — Post-turn `RemoveMessage` cleanup node.
5. `5_stm_summarization.ipynb` — Conditional rolling conversation `summary` + message pruning.

### Long-Term Memory (LTM)
6. `6_ltm_basics.ipynb` — `InMemoryStore` namespaces, put/get/search, and semantic embedding index.
7. `7_ltm_implementation.ipynb` — Structured LLM memory extraction (`MemoryDecision`), deduplication (`is_new`), and `remember` -> `chat` graph.
8. `8_ltm_postgres.ipynb` — Persistent `PostgresStore` across restarts.

## Dependencies & Postgres Setup (Windows PowerShell)

- **Provider:** OpenAI (`OPENAI_API_KEY` for `ChatOpenAI` and `OpenAIEmbeddings`).
- **Postgres notebooks (`2` and `8`):**
```powershell
docker compose up -d
```
Starts `postgres:16` on `localhost:5442` (`postgres`/`postgres`).
