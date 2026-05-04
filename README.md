# Food Delivery Agents

> **The binding repo for the [TraceVerse Community](https://huggingface.co/traceverse-community) food / grocery / dineout agent stack.** Reference agents, eval runners, framework patterns, and the docs that tie everything together. The runnable artifacts live on the Hub.

If you're building an LLM agent that orders food, fills a grocery cart, or books a table — this is the place to start. Trace it with `genai-otel-instrument`, evaluate it on three SmolTrace datasets, run it against three live MCP servers, no API keys required.

---

## The stack at a glance

```
                    ┌──────────────────────────────────┐
                    │  THIS REPO (binding / glue)       │
                    │  examples/  docs/  workflow/      │
                    └──────────────────────────────────┘
                              │  uses
            ┌─────────────────┼─────────────────┐
            ▼                 ▼                 ▼
 ┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐
 │ MCP servers (HF) │ │ Eval datasets HF │ │ OSS libraries    │
 │ • food-delivery  │ │ • food-delivery  │ │ • genai-otel-    │
 │ • instamart      │ │ • instamart      │ │   instrument     │
 │ • dineout        │ │ • dineout        │ │ • SmolTrace      │
 │ 18 tools total   │ │ 215 tasks total  │ │ • TraceMind      │
 └──────────────────┘ └──────────────────┘ └──────────────────┘
```

| Surface | MCP server (Space) | Eval suite (Dataset) | Tools |
|---|---|---|---|
| Food delivery | [`food-delivery-mcp`](https://huggingface.co/spaces/traceverse-community/food-delivery-mcp) | [`food-delivery-evals`](https://huggingface.co/datasets/traceverse-community/food-delivery-evals) (111 tasks) | 7 |
| Grocery / Instamart | [`instamart-mcp`](https://huggingface.co/spaces/traceverse-community/instamart-mcp) | [`instamart-evals`](https://huggingface.co/datasets/traceverse-community/instamart-evals) (59 tasks) | 6 |
| Dineout / Reservations | [`dineout-mcp`](https://huggingface.co/spaces/traceverse-community/dineout-mcp) | [`dineout-evals`](https://huggingface.co/datasets/traceverse-community/dineout-evals) (45 tasks) | 5 |

**Plus 18 mirrored SmolTrace datasets** (travel, ecommerce, healthcare, finance, customer-support, real-estate, education, food-delivery, social-media, recruitment, smart-home, legal, food-delivery-v2, apm, aiops, devops, secops, mlops) under [`traceverse-community`](https://huggingface.co/traceverse-community/datasets) for cross-domain evaluation.

---

## Quick start (60 seconds)

```bash
git clone https://github.com/traceverse-community/food-delivery-agents
cd food-delivery-agents/examples
pip install -r requirements.txt

python 01_zero_to_traced.py
```

That's it. The script calls the public food-delivery MCP server, every LLM and tool call is traced, you can paste the trace ID into [TraceMind](https://huggingface.co/spaces/MCP-1st-Birthday/TraceMind) to inspect.

---

## How to ...

### 1. Connect an agent to an MCP server

Three MCP endpoints, all live, no auth:

```
https://traceverse-community-food-delivery-mcp.hf.space/gradio_api/mcp/sse
https://traceverse-community-instamart-mcp.hf.space/gradio_api/mcp/sse
https://traceverse-community-dineout-mcp.hf.space/gradio_api/mcp/sse
```

Each Space has an `agents.md` at its root with the full tool surface, example client code (vanilla MCP, smolagents, LangGraph + langchain-mcp-adapters), seeded test data, and gotchas. Read those first.

### 2. Trace your agent (1 line of code)

```python
from genai_otel_instrument import instrument

instrument(
    service_name="my-agent",
    otlp_endpoint="http://localhost:4318",  # or point at your TraceMind endpoint
    redact_pii=True,                         # default
)
```

Works with any framework that calls an LLM API — LangGraph, CrewAI, OpenAI Agents SDK, smolagents, vanilla `openai`, `anthropic`. See [docs/observability-101.md](./docs/observability-101.md) for what traces look like and what to look for first.

### 3. Run an evaluation

```bash
pip install smoltrace

# any of the three eval suites
python -m smoltrace eval \
    --agent ./examples/01_zero_to_traced.py \
    --dataset traceverse-community/food-delivery-evals
```

Get a numerical score on success rate, cost, latency, and tool-call count. See [docs/architecture.md](./docs/architecture.md) for how the eval harness composes with the MCP servers and trace pipeline.

### 4. Submit to the public leaderboard

Open a PR adding your agent under `examples/community/<your-handle>/`. The [GitHub Action workflow](./.github/workflows/leaderboard.yml) runs the eval against [`food-delivery-evals`](https://huggingface.co/datasets/traceverse-community/food-delivery-evals) and posts your rank as a PR comment.

---

## Agent patterns

The [`examples/`](./examples/) directory ships with reference patterns. Each is a single-file example you can read in 5 minutes:

| File | Pattern | Framework |
|---|---|---|
| [`01_zero_to_traced.py`](./examples/01_zero_to_traced.py) | Bare-minimum traced agent — direct MCP HTTP calls + `genai-otel-instrument` | none / vanilla |
| `02_smolagents_tool_agent.py` *(coming soon)* | `ToolCallingAgent` consuming MCP tools, using the dataset's prompt template | smolagents |
| `03_langgraph_react.py` *(coming soon)* | `create_react_agent` with `langchain-mcp-adapters` for multi-server routing | LangGraph |
| `04_eval_run.py` *(coming soon)* | One-command eval runner that submits to the SmolTrace leaderboard | smoltrace |

The pattern across all of them: **one line for instrumentation, MCP URL from env var, dataset id from env var.** No magic — everything is composable.

---

## Documentation

- [Architecture](./docs/architecture.md) — how the triplet × 3 surfaces composes.
- [Observability 101](./docs/observability-101.md) — traces and OTel for newcomers.
- [PII and safety](./docs/pii-and-safety.md) — defaults, opt-outs, what redaction covers.
- [MCP spec mapping](./docs/swiggy-mapping.md) — divergence tracker for real provider specs.
- [Production-grade companion](./docs/enterprise.md) — for regulated / on-prem deployments.

---

## Why this stack exists

Public MCP programs (like [Swiggy's MCP Builders Club](https://mcp.swiggy.com/builders/)) gate prod API access behind a review process. Builders are stuck on `localhost` until they're approved, with nothing realistic to develop or evaluate against. This stack closes that gap:

- The **MCP servers** give you a production-shaped surface to call right now.
- The **eval datasets** let you measure how good your agent is at calling them.
- The **`genai-otel-instrument`** wiring lets you see exactly what your agent did and what it cost.
- The **leaderboard** lets you compare yourself to other builders on the same tasks.

When you finally get prod keys from a real provider, you change one env var and your agent is unchanged.

---

## License

Apache 2.0. See [LICENSE](./LICENSE).

## Contributing

PRs welcome. See [CONTRIBUTING.md](./CONTRIBUTING.md). No CLA.

To update an MCP server or eval dataset, `hf clone` the relevant Hub repo, change, push — those are the canonical homes for those artifacts. This GitHub repo is for docs, examples, and the leaderboard workflow.

## Powered by

[`genai-otel-instrument`](https://github.com/Mandark-droid/genai_otel_instrument) · [SmolTrace](https://github.com/Mandark-droid/SMOLTRACE) · [TraceMind](https://huggingface.co/spaces/MCP-1st-Birthday/TraceMind) · [TraceMind MCP Server](https://huggingface.co/spaces/MCP-1st-Birthday/TraceMind-mcp-server)

Maintained by the [TraceVerse Community](https://huggingface.co/traceverse-community).
