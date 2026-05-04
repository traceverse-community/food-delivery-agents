# Examples

Reference agents wired with `genai-otel-instrument` and pointed at the mock MCP server.

| File | What it shows |
|---|---|
| [`01_zero_to_traced.py`](./01_zero_to_traced.py) | Minimal agent — call the MCP server, get traces, view in TraceMind. |
| `02_langgraph_agent.py` *(coming soon)* | LangGraph workflow with tool routing across all three surfaces. |
| `03_crewai_agent.py` *(coming soon)* | CrewAI multi-agent variant. |
| `04_eval_run.py` *(coming soon)* | Run the SmolTrace task dataset against your agent and submit to the leaderboard. |

## Setup

```bash
pip install -r requirements.txt
```

## Run

Start the mock MCP server first (see [`../mock-mcp/`](../mock-mcp/)), then:

```bash
python 01_zero_to_traced.py
```

Open a TraceMind viewer to see your traces:

- Public Space: https://huggingface.co/spaces/MCP-1st-Birthday/TraceMind
- Self-hosted: see TraceMind docs.

## Going to prod

Set these env vars to point at real MCP endpoints:

```bash
export MCP_FOOD_URL="https://api.your-mcp-provider.example/food"
export MCP_FOOD_API_KEY="..."
# ... same for instamart and dineout
```

Examples auto-detect: if no env var is set, they fall back to the local mock at `http://localhost:7860`.
