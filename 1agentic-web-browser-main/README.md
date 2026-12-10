# Agentic Web Browser (Puppeteer MCP + Streamlit)

Interactive web browsing agent powered by `mcp_agent` (`MCPApp`), `OpenAIAugmentedLLM`, and the `@modelcontextprotocol/server-puppeteer` MCP server inside a Streamlit UI.

## How It Works

1. `mcp_agent.config.yaml` configures the `puppeteer` MCP server via `npx -y @modelcontextprotocol/server-puppeteer` and sets `openai.default_model` to `gpt-4.1-mini-2025-04-14`.
2. `main.py` initializes `MCPApp(name="streamlit_mcp_agent")`, spawns an `Agent(name="browser", server_names=["puppeteer"])`, attaches `OpenAIAugmentedLLM`, and executes multi-step natural-language browsing commands (navigate, click, scroll, screenshot, summarize).

## Run Locally (Windows PowerShell)

- **Prerequisites:** Node.js (`npx` available on `PATH`) and `OPENAI_API_KEY` in `.env`.
```powershell
pip install -r requirements.txt
streamlit run main.py
```
