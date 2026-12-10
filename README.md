<div align="center">

# Agentic AI with LangGraph — Revision Handbook

**From deterministic `StateGraph` pipelines to multi-agent fan-out, Human-in-the-Loop, MCP, Memory, LangSmith observability, Corrective RAG, and Self-RAG.**

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![LangGraph](https://img.shields.io/badge/LangGraph-Stateful_Agents-1C3C3C?style=for-the-badge)](https://langchain-ai.github.io/langgraph/)
[![Groq & OpenAI](https://img.shields.io/badge/LLMs-Groq_%7C_OpenAI-F55036?style=for-the-badge)](https://groq.com/)
[![RAG & Embeddings](https://img.shields.io/badge/RAG-FAISS_%7C_HuggingFace_%7C_Tavily-06B6D4?style=for-the-badge)](https://python.langchain.com/)
[![LangSmith](https://img.shields.io/badge/Observability-LangSmith-10B981?style=for-the-badge)](https://smith.langchain.com/)

<img src="docs/assets/langgraph_decision_flow.svg" alt="Animated LangGraph execution diagram showing START flowing into a decision or chat node, branching to either direct response or tool/retrieval execution with relevance/support verification and a feedback loop back to the decision node before END" width="100%">

[Start here](#start-here) · [Revise by topic](#revise-by-topic) · [Run locally](#run-locally) · [Projects](#projects)

</div>

---

> **Why this repo exists:** A curated, deduplicated LangGraph learning workspace and 2-minute interview revision handbook by **Uday Prakash Rastogi**. Har topic ke saath exact file link, key state fields/functions, provider requirements, and ek concrete trace input diya hai — *taaki revision ke time 2 minute mein poora graph dimaag mein reload ho jaaye.*

---

<a id="start-here"></a>
## Start Here: Recommended Learning Sequence

If you are visiting for the first time, follow these five checkpoints in order:

1. **Zero-API Graph Mechanics** — Open [`Sequential Workflows/1_bmi_workflow.ipynb`](Sequential%20Workflows/1_bmi_workflow.ipynb) (`BMIState` -> partial state dict updates) and [`Parallel Workflows/4_batsman_workflow.ipynb`](Parallel%20Workflows/4_batsman_workflow.ipynb) (parallel fan-out returning partial keys).
2. **Routing, Loops & Reducers** — Read [`Conditional Workflow/7_review_reply_workflow.ipynb`](Conditional%20Workflow/7_review_reply_workflow.ipynb) and [`Iterative Workflows/8_X_post_generator.ipynb`](Iterative%20Workflows/8_X_post_generator.ipynb) (`Annotated[list[str], operator.add]` + `max_iteration` stop condition).
3. **Stateful Chatbots, Tools & HITL** — Trace [`11_tools.ipynb`](11_tools.ipynb) (`ToolNode` + `tools_condition`), [`chatbot_cli.py`](chatbot_cli.py) (`InMemorySaver`), and [`chatbot_with_hitl.py`](chatbot_with_hitl.py) (`interrupt()` + `Command(resume=...)`).
4. **Corrective RAG vs Self-RAG** — Compare [`Corrective-rag-main/6_ambiguous.ipynb`](Corrective-rag-main/6_ambiguous.ipynb) with [`self-rag-main/self_rag_step7.ipynb`](self-rag-main/self_rag_step7.ipynb).
5. **Production Multi-Agent App** — Explore [`Blog Writing Agent/bwa_backend.py`](Blog%20Writing%20Agent/bwa_backend.py) (`Send` fan-out + reducer subgraph + Pydantic validation + 14 unit tests).

---

<a id="revise-by-topic"></a>
## Revise by Topic (2-Minute Interview Index)

| Topic | Open the implementation | What to trace | Quick recall |
|---|---|---|---|
| **0–1. StateGraph & Partial Updates** | [`1_bmi_workflow.ipynb`](Sequential%20Workflows/1_bmi_workflow.ipynb) | `BMIState`, `calculate_bmi()`, `label_bmi()` | Nodes return partial `dict` updates; LangGraph merges them into state. *Bas changed key return karo.* |
| **2–3. Sequential Prompt Chaining** | [`3_prompt_chaining.ipynb`](Sequential%20Workflows/3_prompt_chaining.ipynb) | `BlogState` (`outline`, `content`, `rating`), `create_outline` -> `create_blog` -> `evaluate_blog` | Linear `START -> n1 -> n2 -> n3 -> END`. Groq `llama-3.1-8b-instant` adaptation (+ OpenAI original in [`Langgraph-Tutorials/3_prompt_chaining.ipynb`](Langgraph-Tutorials/3_prompt_chaining.ipynb)). |
| **4–5. Parallel Fan-Out & Reducers** | [`4_batsman_workflow.ipynb`](Parallel%20Workflows/4_batsman_workflow.ipynb) · [`5_UPSC_essay_workflow.ipynb`](Parallezation%20Workflow/5_UPSC_essay_workflow.ipynb) | `UPSCState.individual_scores: Annotated[List[float], operator.add]`, `final_evaluation()` | Parallel branches must NOT overwrite the same key unless it has a reducer (`operator.add`). *Bina reducer ke parallel write collide karega.* |
| **6–7. Conditional Routing** | [`6_quadratic_equation_workflow.ipynb`](Conditional%20Workflow/6_quadratic_equation_workflow.ipynb) · [`7_review_reply_workflow.ipynb`](Conditional%20Workflow/7_review_reply_workflow.ipynb) | `check_condition()`, `check_sentiment()`, `add_conditional_edges()` | Router returns next node name from state (`positive_response` vs `run_diagnosis`). No backward edge = one-shot branch. |
| **8. Iterative Generate–Eval Loop** | [`8_X_post_generator.ipynb`](Iterative%20Workflows/8_X_post_generator.ipynb) | `TweetState` (`iteration`, `max_iteration`, `tweet_history`), `route_evaluation()` | Backward edge `optimize -> evaluate` + hard `iteration >= max_iteration` guard prevents infinite loops. |
| **9. Basic Chatbot & CLI** | [`9_basic_chatbot.ipynb`](Chatbot%20Serial%20Implementing%20Feature/9_basic_chatbot.ipynb) · [`chatbot_cli.py`](chatbot_cli.py) | `ChatState.messages: Annotated[list[BaseMessage], add_messages]`, `InMemorySaver` | `add_messages` appends new messages (and updates by ID) instead of overwriting history. |
| **10. Persistence & Time-Travel** | [`10_persistence.ipynb`](Chatbot%20Serial%20Implementing%20Feature/10_persistence.ipynb) | `get_state()`, `get_state_history()`, `update_state()`, `topic_checkpoint_id` | Re-invoking with `None` and a past `checkpoint_id` replays or forks execution from that snapshot. |
| **11. Tool Calling (ReAct Loop)** | [`11_tools.ipynb`](11_tools.ipynb) | `llm.bind_tools(tools)`, `ToolNode`, `tools_condition` (`chat_node <-> tool_node`) | `tools_condition` checks `last_message.tool_calls`; if non-empty -> `tool_node`, else -> `END`. |
| **12. MCP Client & Servers** | [`chatbot_mcp.py`](mcp-client-langgraph/chatbot_mcp.py) · [`math_server.py`](mcp-client-langgraph/math_server.py) | `MultiServerMCPClient` (`stdio` + `streamable_http`), `await client.get_tools()` | Connects local `FastMCP` stdio tools + remote HTTP MCP tools into one `ToolNode`. |
| **13. Agentic PDF RAG Tool** | [`13_rag.ipynb`](Chatbot%20Serial%20Implementing%20Feature/13_rag.ipynb) | `PyPDFLoader` -> `FAISS` -> `@tool def rag_tool`, `ToolNode` | Wraps retrieval as a callable tool so the LLM decides *when* to query the PDF (`intro-to-ml.pdf`). |
| **14. Human-in-the-Loop (HITL)** | [`chatbot_with_hitl.py`](chatbot_with_hitl.py) · [`14_hitl.ipynb`](Chatbot%20Serial%20Implementing%20Feature/14_hitl.ipynb) | `interrupt(...)`, `result["__interrupt__"]`, `Command(resume=decision)` | Checkpointer is mandatory: `interrupt()` freezes state and resumes only when `Command(resume=...)` arrives on the same `thread_id`. |
| **15. Subgraphs (Separate vs Shared State)** | [`15_subgraphs.ipynb`](15_subgraphs.ipynb) · [`15_subgraph_shared.ipynb`](15_subgraph_shared.ipynb) | `SubState` wrapper node vs passing compiled `subgraph` directly as a node | Separate `SubState` needs a mapping wrapper function; shared `ParentState` plugs `subgraph` directly into `add_node()`. |
| **16. Full-Stack Streamlit + SQLite** | [`streamlit_frontend_database.py`](Chatbot-in-langgraph/streamlit_frontend_database.py) · [`langgraph_tool_backend.py`](LANGGRAPH-CHATBOT/langgraph_tool_backend.py) | `SqliteSaver`, `retrieve_all_threads()`, `stream_mode="messages"` | Persists threads in local `chatbot.db`; Groq styled UI in `LANGGRAPH-CHATBOT`, full 7-step stack in `Chatbot-in-langgraph`. |
| **17. LangSmith Observability** | [`2_sequential_chain.py`](LangSmith%20Master/2_sequential_chain.py) · [`3_rag_v4.py`](LangSmith%20Master/3_rag_v4.py) · [`5_langgraph.py`](LangSmith%20Master/5_langgraph.py) | `@traceable`, `run_name`, `tags`, `metadata`, `.indices/` FAISS cache | `@traceable` nests Python helper spans inside LangSmith traces; v4 caches FAISS by SHA-256 PDF+chunk fingerprint. |
| **18. Memory (STM & LTM)** | [`5_stm_summarization.ipynb`](memory-in-llms-main/5_stm_summarization.ipynb) · [`7_ltm_implementation.ipynb`](memory-in-llms-main/7_ltm_implementation.ipynb) · [`8_ltm_postgres.ipynb`](memory-in-llms-main/8_ltm_postgres.ipynb) | `RemoveMessage`, `InMemoryStore`, `PostgresStore`, `MemoryDecision` | **STM** = thread-scoped `Checkpointer` (trim/delete/summarize). **LTM** = cross-thread `BaseStore` namespaced by `user_id`. |
| **19. Corrective RAG (CRAG)** | [`3_retrieval_evaluator.ipynb`](Corrective-rag-main/3_retrieval_evaluator.ipynb) · [`6_ambiguous.ipynb`](Corrective-rag-main/6_ambiguous.ipynb) | `eval_each_doc_node`, `rewrite_query_node`, `web_search_node`, `refine` | Grades retrieved chunks (`CORRECT`/`INCORRECT`/`AMBIGUOUS`); triggers `rewrite_query -> Tavily` + sentence-level `KeepOrDrop` refinement. |
| **20. Self-RAG** | [`self_rag_step1.ipynb`](self-rag-main/self_rag_step1.ipynb) · [`self_rag_step7.ipynb`](self-rag-main/self_rag_step7.ipynb) · [`self_rag_web.ipynb`](self-rag-main/self_rag_web.ipynb) | `decide_retrieval`, `is_relevant`, `is_sup`, `revise_answer`, `is_use`, `rewrite_question` | Self-reflective loop: retrieval gate -> relevance filter -> `IsSUP` anti-hallucination revision loop -> `IsUSE` utility -> query rewrite. |
| **21. Browser MCP Agent** | [`main.py`](1agentic-web-browser-main/main.py) · [`mcp_agent.config.yaml`](1agentic-web-browser-main/mcp_agent.config.yaml) | `MCPApp`, `Agent(server_names=["puppeteer"])`, `OpenAIAugmentedLLM` | Drives Puppeteer MCP server (`npx @modelcontextprotocol/server-puppeteer`) from natural-language Streamlit commands. |
| **22. Blog Writing Multi-Agent** | [`bwa_backend.py`](Blog%20Writing%20Agent/bwa_backend.py) · [`5_bwa_image.ipynb`](Blog%20Writing%20Main%20Files/5_bwa_image.ipynb) | `router_node`, `research_node`, `orchestrator_node`, `Send("worker", ...)`, `reducer_subgraph` | Adaptive router (`closed_book`/`hybrid`/`open_book`) -> Tavily -> Pydantic `Plan` -> `Send` parallel workers -> image reducer subgraph. |

---

## Topic Deep Dive: What to Trace & Exact Inputs

<details>
<summary><strong>1. Foundations: Sequential, Parallel, Conditional & Iterative Workflows (Folders 1–5)</strong></summary>

- **Problem solved:** Replaces brittle single-prompt chains with typed state transitions, deterministic parallel aggregation, conditional routing, and bounded critique-refine loops.
- **Open first:** [`Sequential Workflows/1_bmi_workflow.ipynb`](Sequential%20Workflows/1_bmi_workflow.ipynb) (no API key needed), then [`Conditional Workflow/7_review_reply_workflow.ipynb`](Conditional%20Workflow/7_review_reply_workflow.ipynb) and [`Iterative Workflows/8_X_post_generator.ipynb`](Iterative%20Workflows/8_X_post_generator.ipynb).
- **Key state & functions:**
  - `3_prompt_chaining.ipynb`: `BlogState` (`title`, `outline`, `content`, `rating`).
  - `5_UPSC_essay_workflow.ipynb`: `UPSCState` with `individual_scores: Annotated[list[float], operator.add]` + `parse_evaluation()` JSON fallback for Groq structured output quirks.
  - `7_review_reply_workflow.ipynb`: `ReviewState` (`sentiment`, `diagnosis`), `check_sentiment()` routing to `positive_response` vs `run_diagnosis -> negative_response`.
  - `8_X_post_generator.ipynb`: `TweetState` (`evaluation`, `feedback`, `iteration`, `max_iteration`, `tweet_history`, `feedback_history`).
- **Providers:** Groq (`llama-3.1-8b-instant` / `openai/gpt-oss-120b`) in topic folders; OpenAI (`gpt-4o-mini`) in [`Langgraph-Tutorials/`](Langgraph-Tutorials/).
- **Trace one input:** In `6_quadratic_equation_workflow.ipynb`, trace `{'a': 4, 'b': -5, 'c': -4}` -> `discriminant = 89 > 0` -> `check_condition()` returns `"real_roots"`.

</details>

<details>
<summary><strong>2. Stateful Chatbots, Persistence, Tools, MCP & HITL (Notebooks 9–14 + Root Scripts)</strong></summary>

- **Problem solved:** Adds memory across turns, checkpoint inspection/time-travel, external tool execution, MCP server tools, PDF RAG tools, and human approval gates before side-effecting actions.
- **Open first:** [`11_tools.ipynb`](11_tools.ipynb) and [`chatbot_with_hitl.py`](chatbot_with_hitl.py).
- **Key state & functions:**
  - `10_persistence.ipynb`: `get_state_history(config1)` + dynamic `topic_checkpoint_id` lookup + `update_state()`.
  - `11_tools.ipynb`: `ChatState.messages` with `add_messages`, `calculator`, `DuckDuckGoSearchRun`, `get_stock_price` (`ALPHAVANTAGE_API_KEY`), `ToolNode(tools)`, `tools_condition`.
  - `chatbot_with_hitl.py`: `purchase_stock()` calls `interrupt(f"Approve buying {quantity} shares of {symbol}? (yes/no)")`; CLI catches `result.get("__interrupt__", [])` and resumes via `Command(resume=decision)`.
  - `mcp-client-langgraph/chatbot_mcp.py`: `MultiServerMCPClient` with `stdio` (`math_server.py`) + `streamable_http` expense server, plus empty-list `msg.content` cleanup for Groq.
- **Providers:** Groq (`openai/gpt-oss-120b` / `llama-3.1-8b-instant`) for `9`, `10`, `11_tools.ipynb`, `chatbot_cli.py`, `mcp-client-langgraph/`; OpenAI for `13_rag.ipynb` (`intro-to-ml.pdf`), `14_hitl.ipynb`, `chatbot_with_hitl.py`, `chatbot_without_hitl.py` (Groq HITL variants live in [`Langgraph-Tutorials/14_hitl_groq.ipynb`](Langgraph-Tutorials/14_hitl_groq.ipynb) and [`Langgraph-Tutorials/chatbot_with_hitl_groq.py`](Langgraph-Tutorials/chatbot_with_hitl_groq.py)).
- **Trace one input:** In `chatbot_with_hitl.py`, enter `"Buy 10 shares of AAPL"` -> `chat_node` requests `purchase_stock` -> `interrupt()` pauses graph -> CLI prints `HITL: Approve buying 10 shares of AAPL? (yes/no)` -> enter `"yes"` -> `Command(resume="yes")` finishes tool execution and returns order confirmation.

</details>

<details>
<summary><strong>3. Subgraphs, Streamlit Backends & LangSmith Observability</strong></summary>

- **Problem solved:** Modularizes reusable sub-workflows (`SubState` vs shared `ParentState`), persists multi-thread UI chats in SQLite (`SqliteSaver`), and instruments chains/graphs with `@traceable` spans and cached FAISS indices.
- **Open first:** [`15_subgraphs.ipynb`](15_subgraphs.ipynb) vs [`15_subgraph_shared.ipynb`](15_subgraph_shared.ipynb), then [`LangSmith Master/5_langgraph.py`](LangSmith%20Master/5_langgraph.py).
- **Key state & functions:**
  - `15_subgraphs.ipynb`: `SubState` (`input_text`, `output_text`) invoked explicitly inside parent node `translate_answer()`.
  - `15_subgraph_shared.ipynb`: `subgraph_builder = StateGraph(ParentState)` added directly via `parent_builder.add_node("translate", subgraph)`.
  - `LangSmith Master/3_rag_v4.py`: `setup_pipeline(pdf_path, chunk_size, chunk_overlap, embed_model_name)` hashes PDF + parameters to cache FAISS under `.indices/`.
- **Providers:** `15_subgraphs*.ipynb` & `Chatbot-in-langgraph/` use OpenAI; `LANGGRAPH-CHATBOT/`, `Observability In Lngrph/` (except `langraph_rag_backend.py`), and `LangSmith Master/` use Groq + local `HuggingFaceEmbeddings("sentence-transformers/all-MiniLM-L6-v2")`.
- **Trace one input:** In `15_subgraphs.ipynb`, trace `{'question': 'What is quantum physics'}` -> `generate_answer` writes `answer_eng` -> `translate_answer` maps `answer_eng -> input_text` into `subgraph.invoke(...)` -> writes `answer_hin`.

</details>

<details>
<summary><strong>4. Memory (STM & LTM), Corrective RAG & Self-RAG</strong></summary>

- **Problem solved:** Prevents context overflow in long conversations (STM), persists user facts across threads (LTM), and corrects bad retrieval via chunk grading, web fallback, and grounding verification.
- **Open first:** [`memory-in-llms-main/7_ltm_implementation.ipynb`](memory-in-llms-main/7_ltm_implementation.ipynb), [`Corrective-rag-main/6_ambiguous.ipynb`](Corrective-rag-main/6_ambiguous.ipynb), and [`self-rag-main/self_rag_step7.ipynb`](self-rag-main/self_rag_step7.ipynb).
- **Important Self-RAG Step 1 behavior (`self-rag-main/self_rag_step1.ipynb`):**
  - In Step 1, `g.add_edge("retrieve", END)` is a **temporary terminal edge** for the retrieval route (before Step 3 adds `generate_from_context`).
  - When you invoke `{"question": "Who is the CEO Of Nexa AI", "need_retrieval": False, "docs": [], "answer": ""}`, `decide_retrieval` sets `need_retrieval = True`, `retrieve` populates `result["docs"]` with 4 chunks from `documents/Company_Profile.pdf` / `Product_and_Pricing.pdf`, and the graph terminates immediately — so **`result["answer"]` stays `""` (blank)**.
  - To verify Step 1's retrieval path, inspect `result["need_retrieval"]` (`True`) and `result["docs"]` (`[Document(...), ...]`); generation from retrieved docs begins in [`self_rag_step3.ipynb`](self-rag-main/self_rag_step3.ipynb).
- **Providers:**
  - `memory-in-llms-main/`: OpenAI (`gpt-4o-mini`, `text-embedding-3-small`) + optional Docker Postgres (`docker-compose.yml` on port `5442`).
  - `Corrective-rag-main/`: OpenAI (`gpt-4o-mini`, `text-embedding-3-large`) + Tavily (`4`–`6`) + user-supplied `documents/book1.pdf`..`book3.pdf`.
  - `self-rag-main/`: Groq (`llama-3.3-70b-versatile`) + local `HuggingFaceEmbeddings` + included synthetic `documents/*.pdf` + optional Tavily (`self_rag_web.ipynb`).

</details>

---

<a id="projects"></a>
## Multi-File Projects (With Local READMEs)

| Project | Stack & Provider | Highlights | Local Guide |
|---|---|---|---|
| **BlogStudio AI** (`Blog Writing Agent/`) | LangGraph `Send` + Groq (`qwen/qwen3.8-27b`) + Tavily + Cloudflare FLUX.1-schnell + Streamlit | Dual-surface SaaS landing + 5-tab Writing Studio, retry/backoff, `14 passed` unit tests | [`Blog Writing Agent/README.md`](Blog%20Writing%20Agent/README.md) |
| **Blog Writing Progressive Series** (`Blog Writing Main Files/`) | 5 notebooks + modular `bwa_backend.py` / `bwa_utils.py` + Docker + CI | Step-by-step build from basic orchestrator-worker to image placement; `50 passed` tests | [`Blog Writing Main Files/README.md`](Blog%20Writing%20Main%20Files/README.md) |
| **Blog Writing Reference** (`blog-writing-agent-main/`) | OpenAI (`gpt-4.1-mini`) + Tavily + Google Gemini (`gemini-2.5-flash-image`) | Original OpenAI/Gemini variant (links Step 1 to `Blog Writing Main Files`) | [`blog-writing-agent-main/README.md`](blog-writing-agent-main/README.md) |
| **Chatbot in LangGraph** (`Chatbot-in-langgraph/`) | OpenAI + `SqliteSaver` + DuckDuckGo + MCP + FAISS RAG + Streamlit | 7 progressive Streamlit UIs & 5 backends | [`Chatbot-in-langgraph/README.md`](Chatbot-in-langgraph/README.md) |
| **Groq Styled Chatbots** (`LANGGRAPH-CHATBOT/`) | Groq (`llama-3.3-70b-versatile`) + custom gradient Streamlit CSS | Groq backends & styled basic/streaming/threading/DB frontends | [`LANGGRAPH-CHATBOT/README.md`](LANGGRAPH-CHATBOT/README.md) |
| **Observability Backends** (`Observability In Lngrph/`) | Groq (`openai/gpt-oss-120b`) + LangSmith + `DuckDuckGoSearchAPIWrapper` | Hardened backends run via `PYTHONPATH` with `Chatbot-in-langgraph` UIs | [`Observability In Lngrph/README.md`](Observability%20In%20Lngrph/README.md) |
| **LangSmith Master** (`LangSmith Master/`) | Groq (`qwen/qwen3.8-27b`) + `HuggingFaceEmbeddings` + FAISS + LangSmith | `1_simple_llm_call.py` to `5_langgraph.py`, `sitecustomize.py`, `smoke_test.py` | [`LangSmith Master/README.md`](LangSmith%20Master/README.md) |
| **MCP Client & FastMCP Server** (`mcp-client-langgraph/`) | Groq (`openai/gpt-oss-120b`) + `langchain-mcp-adapters` + `FastMCP` | Sync/async calculator + `MultiServerMCPClient` (`stdio` + `streamable_http`) | [`mcp-client-langgraph/README.md`](mcp-client-langgraph/README.md) |
| **Agentic Web Browser** (`1agentic-web-browser-main/`) | `mcp_agent` + OpenAI (`gpt-4.1-mini`) + Puppeteer MCP (`npx`) + Streamlit | Natural-language browser navigation, click, scroll, screenshot, summarize | [`1agentic-web-browser-main/README.md`](1agentic-web-browser-main/README.md) |
| **Memory in LLMs** (`memory-in-llms-main/`) | OpenAI + `InMemorySaver`/`PostgresSaver` + `InMemoryStore`/`PostgresStore` | 5 STM notebooks + 3 LTM notebooks + Postgres 16 `docker-compose.yml` | [`memory-in-llms-main/README.md`](memory-in-llms-main/README.md) |
| **Corrective RAG** (`Corrective-rag-main/`) | OpenAI (`gpt-4o-mini` + `text-embedding-3-large`) + FAISS + Tavily | 6-notebook CRAG progression (`refine` -> `eval` -> `web` -> `rewrite` -> `ambiguous`) | [`Corrective-rag-main/README.md`](Corrective-rag-main/README.md) |
| **Self-RAG** (`self-rag-main/`) | Groq (`llama-3.3-70b-versatile`) + `HuggingFaceEmbeddings` + FAISS + Tavily | 7-step Self-RAG + `self_rag_web.ipynb` with synthetic NexaAI PDFs included | [`self-rag-main/README.md`](self-rag-main/README.md) |

---

## Code-Grounded Architecture Comparisons

### 1. Sequential vs Parallel Execution
- **Sequential** ([`3_prompt_chaining.ipynb`](Sequential%20Workflows/3_prompt_chaining.ipynb)): `create_outline` -> `create_blog` -> `evaluate_blog`. Each node reads fields written by the previous node; total latency is the sum of steps.
- **Static Parallel Fan-Out** ([`5_UPSC_essay_workflow.ipynb`](Parallezation%20Workflow/5_UPSC_essay_workflow.ipynb)): `START` fans out to `evaluate_language`, `evaluate_analysis`, and `evaluate_thought`, all joining at `final_evaluation`. Shared list accumulation uses `individual_scores: Annotated[list[float], operator.add]`.
- **Dynamic Parallel Fan-Out (`Send`)** ([`Blog Writing Agent/bwa_backend.py`](Blog%20Writing%20Agent/bwa_backend.py)): When task count $N$ isn't known until runtime (`orchestrator_node` outputs a `Plan` with $N$ `Task` objects), `fanout()` returns `[Send("worker", payload) for task in plan.tasks]` and workers append `(task.id, section_md)` into `sections: Annotated[List[tuple[int, str]], operator.add]` so `merge_content` can sort deterministically by `task_id`.

### 2. Conditional Routing vs Iteration
- **Conditional Routing** ([`7_review_reply_workflow.ipynb`](Conditional%20Workflow/7_review_reply_workflow.ipynb)): `add_conditional_edges("find_sentiment", check_sentiment)` branches once (`positive_response -> END` vs `run_diagnosis -> negative_response -> END`).
- **Iteration** ([`8_X_post_generator.ipynb`](Iterative%20Workflows/8_X_post_generator.ipynb), [`self_rag_step5.ipynb`](self-rag-main/self_rag_step5.ipynb)): Edges cycle back (`optimize -> evaluate` or `revise_answer -> is_sup`). *Yaad rakhna:* Every cycle MUST check an explicit counter (`iteration >= max_iteration` or `retries >= max_retries`) in its conditional router so bad model outputs cannot loop forever.

### 3. Shared vs Separate Subgraph State
- **Separate State** ([`15_subgraphs.ipynb`](15_subgraphs.ipynb)): `SubState` (`input_text`, `output_text`) differs from `ParentState` (`question`, `answer_eng`, `answer_hin`). The parent registers a Python wrapper node `translate_answer(state)` that maps `answer_eng -> input_text`, calls `subgraph.invoke(...)`, and returns `{"answer_hin": result["output_text"]}`.
- **Shared State** ([`15_subgraph_shared.ipynb`](15_subgraph_shared.ipynb)): `subgraph_builder = StateGraph(ParentState)` shares the exact `ParentState` keys, so the parent registers the compiled graph directly: `parent_builder.add_node("translate", subgraph)`.

### 4. Chatbot With vs Without Human Approval (HITL)
- **Without HITL** ([`chatbot_without_hitl.py`](chatbot_without_hitl.py)): `purchase_stock(symbol, quantity)` executes immediately inside `ToolNode` and returns `"Purchase order placed..."`.
- **With HITL** ([`chatbot_with_hitl.py`](chatbot_with_hitl.py)): `purchase_stock` calls `interrupt(f"Approve buying {quantity} shares of {symbol}? (yes/no)")`. Execution pauses, checkpoint is saved via `MemorySaver`, `result.get("__interrupt__", [])` surfaces the prompt, and the caller resumes the exact paused tool call with `chatbot.invoke(Command(resume=decision), config={"configurable": {"thread_id": thread_id}})`.

### 5. Corrective RAG vs Self-RAG

| Dimension | Corrective RAG ([`6_ambiguous.ipynb`](Corrective-rag-main/6_ambiguous.ipynb)) | Self-RAG ([`self_rag_step7.ipynb`](self-rag-main/self_rag_step7.ipynb)) |
|---|---|---|
| **Always retrieves first?** | Yes (`START -> retrieve -> eval_each_doc`) | No — `decide_retrieval` routes simple general questions to `generate_direct` |
| **Grounding / Relevance check** | Grades each chunk (`DocEvalScore`), derives `CORRECT` / `INCORRECT` / `AMBIGUOUS` | `is_relevant` filters retrieved docs; `is_sup` checks answer against docs; `is_use` checks usefulness |
| **Correction mechanism** | Sentence decomposition + `KeepOrDrop` filter (`refine`) + `rewrite_query -> web_search` (Tavily) | `revise_answer -> is_sup` loop (anti-hallucination) + `rewrite_question -> retrieve` loop (utility) |
| **Providers in this repo** | OpenAI (`gpt-4o-mini` + `text-embedding-3-large`) + Tavily | Groq (`llama-3.3-70b-versatile`) + local `HuggingFaceEmbeddings` (+ Tavily in `self_rag_web.ipynb`) |

---

## Architecture Diagrams (Derived from Actual Graphs)

### Tool-Calling Loop ([`11_tools.ipynb`](11_tools.ipynb))

```mermaid
flowchart TD
    START([START]) --> chat_node["chat_node (llm.bind_tools)"]
    chat_node -->|tools_condition: tool_calls| tool_node["tool_node (Search / Calculator / Stock)"]
    tool_node --> chat_node
    chat_node -->|tools_condition: END| END([END])
```

### Self-RAG Progression: Step 1 Retrieval-Only vs Step 7 Full Loop ([`self_rag_step1.ipynb`](self-rag-main/self_rag_step1.ipynb) · [`self_rag_step7.ipynb`](self-rag-main/self_rag_step7.ipynb))

```mermaid
flowchart TD
    START([START]) --> decide["decide_retrieval"]
    decide -->|need_retrieval = False| gen_direct["generate_direct"] --> END([END])
    decide -->|need_retrieval = True| retrieve["retrieve (FAISS top-k=4)"]
    retrieve -.->|"Step 1 temporary edge (answer stays blank)"| END
    retrieve -->|"Step 2+"| rel["is_relevant"]
    rel -->|none relevant| no_ans["no_answer_found"] --> END
    rel -->|relevant_docs| gen_ctx["generate_from_context"] --> issup["is_sup (grounding check)"]
    issup -->|revise_answer| revise["revise_answer"] --> issup
    issup -->|accept_answer| isuse["is_use (utility check)"]
    isuse -->|useful| END
    isuse -->|not_useful & retries left| rewrite["rewrite_question"] --> retrieve
    isuse -->|max retries| no_ans
```

### Corrective RAG Full Graph ([`6_ambiguous.ipynb`](Corrective-rag-main/6_ambiguous.ipynb))

```mermaid
flowchart LR
    START([START]) --> retrieve["retrieve_node"] --> eval_doc["eval_each_doc_node"]
    eval_doc -->|CORRECT| refine["refine (sentence KeepOrDrop)"]
    eval_doc -->|INCORRECT or AMBIGUOUS| rewrite["rewrite_query_node"] --> web["web_search_node (Tavily)"] --> refine
    refine --> generate["generate"] --> END([END])
```

### BlogStudio AI Multi-Agent Orchestrator–Worker ([`Blog Writing Agent/bwa_backend.py`](Blog%20Writing%20Agent/bwa_backend.py))

```mermaid
flowchart TD
    START([START]) --> router["router_node (closed_book / hybrid / open_book)"]
    router -->|needs_research| research["research_node (Tavily)"] --> orch["orchestrator_node (Pydantic Plan)"]
    router -->|closed_book| orch
    orch -->|"Send('worker', payload) fan-out"| worker["worker_node x N (parallel sections)"]
    worker -->|"operator.add reducer"| merge["reducer: merge_content -> decide_images -> generate_and_place_images"] --> END([END])
```

---

<a id="run-locally"></a>
## Run Locally (Windows PowerShell Quickstart)

### 1. Clone, Create `.venv`, and Install Dependencies

```powershell
git clone https://github.com/udayrastogi0531/Agentic-AI-LangGraph.git
cd Agentic-AI-LangGraph

python -m venv .venv
.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 2. Register the Jupyter Kernel (for `.ipynb` Notebooks)

```powershell
pip install ipykernel jupyter
python -m ipykernel install --user --name agentic-ai --display-name "Python (Agentic AI)"
```
Select **Python (Agentic AI)** in VS Code or JupyterLab when opening any `.ipynb` file.

If [Self-RAG Step 1](self-rag-main/self_rag_step1.ipynb) reports a missing package after a terminal install, run this diagnostic in a notebook cell. It shows which Python runs the notebook and which imports it can find.

```python
import sys
from importlib.util import find_spec

print(sys.executable)
for module in ("langchain_huggingface", "sentence_transformers", "pypdf", "faiss"):
    print(module, "found" if find_spec(module) else "missing")
```

If the interpreter path points outside the project environment, select the project kernel and rerun the cell. To install a missing dependency into that kernel, use `%pip install` in a notebook cell with the matching package name (`langchain-huggingface`, `sentence-transformers`, `pypdf`, or `faiss-cpu` respectively), then restart the kernel.

### 3. Configure `.env` Safely

```powershell
Copy-Item .env.example .env
```
Open `.env` and fill in only the keys needed for the examples you want to run (never commit `.env`):

| Provider / Variable | Used By |
|---|---|
| `GROQ_API_KEY` | `11_tools.ipynb`, `chatbot_cli.py`, `Sequential/Parallezation/Conditional/Iterative Workflows`, `Chatbot Serial (9, 10)`, `LANGGRAPH-CHATBOT`, `Observability In Lngrph`, `LangSmith Master`, `mcp-client-langgraph`, `self-rag-main`, `Blog Writing Agent`, `Blog Writing Main Files` |
| `OPENAI_API_KEY` | `Langgraph-Tutorials` (`2`–`12`), `13_rag.ipynb`, `14_hitl.ipynb`, `15_subgraphs*.ipynb`, `chatbot_with_hitl.py`, `chatbot_without_hitl.py`, `Chatbot-in-langgraph`, `memory-in-llms-main`, `Corrective-rag-main`, `1agentic-web-browser-main`, `blog-writing-agent-main` |
| `TAVILY_API_KEY` | `Corrective-rag-main` (`4`–`6`), `self_rag_web.ipynb`, `Blog Writing Agent`, `Blog Writing Main Files`, `blog-writing-agent-main` |
| `LANGCHAIN_TRACING_V2`, `LANGCHAIN_API_KEY`, `LANGCHAIN_PROJECT` | `LangSmith Master`, `Observability In Lngrph` |
| `ALPHAVANTAGE_API_KEY` | Optional stock lookup tool in `11_tools.ipynb`, `chatbot_with_hitl*.py`, `chatbot_without_hitl.py`, and chatbot backends |
| `WEATHERSTACK_API_KEY` | Optional weather tool in `LangSmith Master/4_agent.py` (with Open-Meteo fallback in `sitecustomize.py`) |
| `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN` | Optional FLUX.1-schnell diagram generation in `Blog Writing Agent` & `Blog Writing Main Files` |
| `GOOGLE_API_KEY` | Optional Gemini image generation in `blog-writing-agent-main` |

### 4. First Example to Run

- **Zero API keys required:** Open [`Sequential Workflows/1_bmi_workflow.ipynb`](Sequential%20Workflows/1_bmi_workflow.ipynb) or [`Parallel Workflows/4_batsman_workflow.ipynb`](Parallel%20Workflows/4_batsman_workflow.ipynb) and run all cells.
- **With `GROQ_API_KEY`:** Run the interactive CLI chatbot or open [`11_tools.ipynb`](11_tools.ipynb):
```powershell
python chatbot_cli.py
```
- **With offline mocked test suite (no API keys needed):**
```powershell
cd "Blog Writing Main Files"
pip install -r requirements.txt pytest
pytest -q
```

### 5. External Textbook PDFs (User-Supplied Locally)

Copyrighted textbooks referenced by RAG notebooks/scripts are **excluded from Git**. Supply your own local copies at these exact paths before running those specific examples:

| Expected Local Path | Used By | Reference Book |
|---|---|---|
| `Chatbot Serial Implementing Feature/intro-to-ml.pdf` | [`13_rag.ipynb`](Chatbot%20Serial%20Implementing%20Feature/13_rag.ipynb) | *Introduction to Machine Learning with Python* (Müller & Guido) |
| `LangSmith Master/islr.pdf` | [`3_rag_v1.py`](LangSmith%20Master/3_rag_v1.py)–[`3_rag_v4.py`](LangSmith%20Master/3_rag_v4.py) | *An Introduction to Statistical Learning* (James et al.) |
| `Corrective-rag-main/documents/book1.pdf`, `book2.pdf`, `book3.pdf` | [`Corrective-rag-main/`](Corrective-rag-main/README.md) (`1`–`6`) | ML reference textbooks (Bishop, Géron, etc.) |

*(Note: `self-rag-main/documents/` already includes the three tiny synthetic NexaAI sample PDFs so Self-RAG runs out of the box.)*

---

## 15-Minute Interview Revision Route

1. **Minutes 0–3 — Core Graph & Reducers:** Skim [`1_bmi_workflow.ipynb`](Sequential%20Workflows/1_bmi_workflow.ipynb) and [`5_UPSC_essay_workflow.ipynb`](Parallezation%20Workflow/5_UPSC_essay_workflow.ipynb) (`operator.add` + parallel fan-out).
2. **Minutes 3–6 — Routing, Loops & Subgraphs:** Trace `route_evaluation` in [`8_X_post_generator.ipynb`](Iterative%20Workflows/8_X_post_generator.ipynb) and compare [`15_subgraphs.ipynb`](15_subgraphs.ipynb) vs [`15_subgraph_shared.ipynb`](15_subgraph_shared.ipynb).
3. **Minutes 6–9 — Tools, Persistence & HITL:** Trace `tools_condition` in [`11_tools.ipynb`](11_tools.ipynb), `update_state` time-travel in [`10_persistence.ipynb`](Chatbot%20Serial%20Implementing%20Feature/10_persistence.ipynb), and `interrupt`/`Command(resume=...)` in [`chatbot_with_hitl.py`](chatbot_with_hitl.py).
4. **Minutes 9–12 — Memory & RAG Patterns:** Contrast STM (`RemoveMessage` / rolling `summary` in [`5_stm_summarization.ipynb`](memory-in-llms-main/5_stm_summarization.ipynb)) with LTM (`BaseStore` in [`7_ltm_implementation.ipynb`](memory-in-llms-main/7_ltm_implementation.ipynb)), then compare CRAG ([`6_ambiguous.ipynb`](Corrective-rag-main/6_ambiguous.ipynb)) vs Self-RAG ([`self_rag_step7.ipynb`](self-rag-main/self_rag_step7.ipynb)).
5. **Minutes 12–15 — Production Multi-Agent & Tracing:** Trace `Send("worker", ...)` + `reducer_subgraph` in [`Blog Writing Agent/bwa_backend.py`](Blog%20Writing%20Agent/bwa_backend.py) and `@traceable` + `.indices/` caching in [`LangSmith Master/3_rag_v4.py`](LangSmith%20Master/3_rag_v4.py).

---

## Interview Questions (Code-Grounded)

1. **Why do parallel branches in LangGraph fail or overwrite each other without a reducer, and how is it fixed here?**
   -> In [`5_UPSC_essay_workflow.ipynb`](Parallezation%20Workflow/5_UPSC_essay_workflow.ipynb) and [`LangSmith Master/5_langgraph.py`](LangSmith%20Master/5_langgraph.py), each parallel node emits `{"individual_scores": [out.score]}` into `Annotated[List[float], operator.add]`, concatenating scores instead of colliding on overwrite. Similarly, [`Blog Writing Agent/bwa_backend.py`](Blog%20Writing%20Agent/bwa_backend.py) accumulates `(task_id, md)` tuples with `operator.add` and sorts by `task_id` in `merge_content`.
2. **How does Human-in-the-Loop pause mid-tool and resume without re-running earlier nodes?**
   -> Look at `purchase_stock` in [`chatbot_with_hitl.py`](chatbot_with_hitl.py): `interrupt(...)` saves the exact graph position via `MemorySaver` (`checkpointer` is mandatory) and surfaces `__interrupt__`; `Command(resume=decision)` on the same `thread_id` resumes inside the interrupted tool call.
3. **When do you wrap a subgraph in a node function vs passing the compiled subgraph directly to `add_node()`?**
   -> Compare [`15_subgraphs.ipynb`](15_subgraphs.ipynb) (`SubState` has `input_text`/`output_text`, so `translate_answer()` translates keys between `ParentState` and `SubState`) with [`15_subgraph_shared.ipynb`](15_subgraph_shared.ipynb) (shared `ParentState` lets `parent_builder.add_node("translate", subgraph)` wire directly).
4. **How do you separate conversation-level memory from cross-session user memory?**
   -> STM uses a thread-scoped `Checkpointer` (`InMemorySaver` / `SqliteSaver` / `PostgresSaver`) managed via `trim_messages`, `RemoveMessage`, or rolling summaries ([`3_stm_trimming.ipynb`](memory-in-llms-main/3_stm_trimming.ipynb)–[`5_stm_summarization.ipynb`](memory-in-llms-main/5_stm_summarization.ipynb)); LTM uses a `BaseStore` (`InMemoryStore` / `PostgresStore`) keyed by `("user", user_id)` namespace ([`7_ltm_implementation.ipynb`](memory-in-llms-main/7_ltm_implementation.ipynb)–[`8_ltm_postgres.ipynb`](memory-in-llms-main/8_ltm_postgres.ipynb)).
5. **What is the concrete architectural difference between CRAG and Self-RAG in this repo?**
   -> CRAG ([`6_ambiguous.ipynb`](Corrective-rag-main/6_ambiguous.ipynb)) always retrieves first, evaluates each document (`CORRECT` / `INCORRECT` / `AMBIGUOUS`), rewrites the query for Tavily web search when needed, and applies sentence-level `KeepOrDrop` refinement. Self-RAG ([`self_rag_step7.ipynb`](self-rag-main/self_rag_step7.ipynb)) gates whether retrieval is even needed (`decide_retrieval`), checks relevance (`is_relevant`), verifies answer grounding in a revision loop (`is_sup` <-> `revise_answer`), and checks utility (`is_use`) before rewriting the query.

---

## Attribution & Author

- **Upstream Tutorial Foundations:** Original OpenAI-based tutorial patterns in [`Langgraph-Tutorials/`](Langgraph-Tutorials/), [`Chatbot-in-langgraph/`](Chatbot-in-langgraph/), [`memory-in-llms-main/`](memory-in-llms-main/), and [`blog-writing-agent-main/`](blog-writing-agent-main/)LangGraph series and are preserved with attribution.
- **Adaptations & Engineering:** Groq (`llama-3.1-8b-instant`, `llama-3.3-70b-versatile`, `openai/gpt-oss-120b`, `qwen/qwen3.8-27b`) ports, JSON structured-output fallbacks, local HuggingFace embeddings, LangSmith tracing + FAISS caching (`LangSmith Master/`), Self-RAG (`self-rag-main/`), Corrective RAG (`Corrective-rag-main/`), MCP integrations, and **BlogStudio AI** (`Blog Writing Agent/` & `Blog Writing Main Files/` with Cloudflare FLUX.1-schnell and 64 automated tests) were built and adapted by **Uday Prakash Rastogi**.

**Uday Prakash Rastogi** · [GitHub](https://github.com/udayrastogi0531) · [LinkedIn](https://www.linkedin.com/in/uday-prakash-rastogi-33b55a2a2/)
