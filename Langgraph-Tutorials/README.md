# LangGraph Tutorials (Upstream Reference & Groq HITL Variants)

Original OpenAI-based reference notebooks from the foundational LangGraph tutorial series (CampusX / Nitish), preserved alongside Uday's Groq HITL adaptations where implementations differ.

## Attribution & Deduplication

- Files in [`Sequential Workflows/`](../Sequential%20Workflows/), [`Parallel Workflows/`](../Parallel%20Workflows/), [`Parallezation Workflow/`](../Parallezation%20Workflow/), [`Conditional Workflow/`](../Conditional%20Workflow/), [`Iterative Workflows/`](../Iterative%20Workflows/), [`Chatbot Serial Implementing Feature/`](../Chatbot%20Serial%20Implementing%20Feature/), and root [`11_tools.ipynb`](../11_tools.ipynb), [`15_subgraphs.ipynb`](../15_subgraphs.ipynb), [`15_subgraph_shared.ipynb`](../15_subgraph_shared.ipynb) contain the deduplicated core workflows and Uday's Groq adaptations.
- This folder preserves the distinct **OpenAI** tutorial versions (`2`, `3`, `5`, `7`, `8`, `9`, `10`, `11`, `12_mcp.py`) plus two **Groq** (`openai/gpt-oss-120b`) HITL adaptations (`14_hitl_groq.ipynb` and `chatbot_with_hitl_groq.py`).

## Environment Variables

- OpenAI notebooks (`2`–`11`, `12_mcp.py`): `OPENAI_API_KEY` (and `ALPHAVANTAGE_API_KEY` for stock quote lookup in `11_tools.ipynb`).
- Groq HITL variants (`14_hitl_groq.ipynb`, `chatbot_with_hitl_groq.py`): `GROQ_API_KEY` (and `ALPHAVANTAGE_API_KEY`).
