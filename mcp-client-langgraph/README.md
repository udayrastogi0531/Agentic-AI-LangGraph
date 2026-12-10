# MCP Client with LangGraph & Groq

Progressive examples moving from synchronous tool calls to async `MultiServerMCPClient` combining a local stdio FastMCP server and a remote streamable HTTP MCP server.

## Files

1. [`chatbot.py`](chatbot.py) — Synchronous `ToolNode` calculator graph using `ChatGroq(model="openai/gpt-oss-120b")`.
2. [`chatbot_async.py`](chatbot_async.py) — Async `ainvoke` conversion of the same calculator graph.
3. [`math_server.py`](math_server.py) — Local FastMCP `stdio` server exposing `add`, `subtract`, `multiply`, `divide`.
4. [`chatbot_mcp.py`](chatbot_mcp.py) — `MultiServerMCPClient` loading both local `stdio` (`math_server.py`) and remote `streamable_http` tools, including empty-content message cleanup for Groq compatibility.

## Run Locally (Windows PowerShell)

```powershell
# Ensure GROQ_API_KEY is set in .env
python chatbot.py
python chatbot_async.py
python chatbot_mcp.py
```
