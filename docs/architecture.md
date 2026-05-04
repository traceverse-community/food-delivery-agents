# Architecture

## How the pieces fit

```
┌──────────────────────────────────────────────────────────────────┐
│                          YOUR AGENT                              │
│  (LangGraph / CrewAI / OpenAI Agents SDK / vanilla openai)       │
│                                                                  │
│  + genai-otel-instrument  ←─ one-line OTel instrumentation       │
└──────────────────────────────────────────────────────────────────┘
        │                                          │
        │  MCP calls                               │  OTLP traces
        ▼                                          ▼
┌──────────────────────────┐         ┌──────────────────────────────┐
│  MCP Server              │         │  TraceMind (HF Space)        │
│  ┌────────────────────┐  │         │  Public trace viewer.        │
│  │  mock-mcp/ (dev)   │  │         │  Cost / latency / errors.    │
│  └────────────────────┘  │         │                              │
│  ┌────────────────────┐  │         │  (or self-hosted)            │
│  │  prod MCP (later)  │  │         └──────────────────────────────┘
│  └────────────────────┘  │
└──────────────────────────┘
        ▲
        │
        │  evaluation harness
        │
┌──────────────────────────────────────────────────────────────────┐
│                          SmolTrace                               │
│  Pulls tasks-dataset from HF, runs your agent, scores it,        │
│  posts a rank to the public leaderboard.                         │
└──────────────────────────────────────────────────────────────────┘
```

## Three modes of use

1. **Pure dev** — agent + mock-mcp + local OTel collector. Fastest iteration loop.
2. **Dev + public viewer** — agent + mock-mcp + TraceMind public Space. Share trace links with collaborators.
3. **Prod** — agent + real MCP endpoints (env-var swap) + your own OTel backend or TraceMind. Mock-to-prod parity is a contract.

## Data flow per request

1. User query enters your agent.
2. Agent decides on a tool call. `genai-otel-instrument` opens a span around the LLM decision and around the tool invocation.
3. Tool call hits the MCP server (mock or prod).
4. Response flows back, instrumentation captures cost, tokens, latency, status.
5. Span exports via OTLP to whatever endpoint you configured.
6. SmolTrace later replays this trace structure to score the agent against task success criteria.

## Why three surfaces?

The mock MCP exposes food / instamart / dineout because real public MCPs (e.g., Swiggy's) span equivalent surfaces. Single-surface mocks teach single-surface agents; we want multi-surface routing in the eval set so agents that win the leaderboard demonstrate real generality.
