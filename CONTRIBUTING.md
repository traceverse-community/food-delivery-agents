# Contributing

PRs welcome. No CLA.

## Quick principles

1. **Mock-to-prod parity is a contract.** If you add a tool to `mock-mcp/`, its response shape must match (or aspire to match) the real provider's published spec. When real specs land, regressions block merge.
2. **Synthetic data only in fixtures.** Do not commit scraped data from any real provider. See [`mock-mcp/fixtures/PROVENANCE.md`](./mock-mcp/fixtures/PROVENANCE.md).
3. **Trace everything.** New examples must be wired with `genai-otel-instrument`. We don't ship un-instrumented agents.
4. **PII redaction stays on by default.** If you add a code path that touches user data, the default config must redact it. Opt-in to keep raw data, never opt-out.

## Local setup

```bash
git clone https://github.com/traceverse-community/food-delivery-agents
cd food-delivery-agents
pip install -e ".[dev]"
pre-commit install
```

## Submitting agents to the leaderboard

Open a PR adding your agent under `examples/community/<your-handle>/`. The GitHub Action runs your agent against the task dataset and posts a leaderboard rank as a PR comment. Top entries get featured in the README.

## Discussions

Open a GitHub Discussion or file an issue. We try to respond within a few days.
