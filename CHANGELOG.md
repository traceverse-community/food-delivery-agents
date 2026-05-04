# Changelog

All notable changes to this project will be documented here. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- Initial repository scaffold for `traceverse-community/food-delivery-agents`.
- `examples/01_zero_to_traced.py` reference agent wired with `genai-otel-instrument`, defaulting to the public MCP Space.
- Documentation set: architecture, observability primer, PII and safety, MCP spec mapping placeholder, production-grade companion.
- GitHub Actions workflow for automated leaderboard submissions on `examples/community/**` PRs.
- Companion artifacts published to the Hub:
  - Space: [`traceverse-community/food-delivery-mcp`](https://huggingface.co/spaces/traceverse-community/food-delivery-mcp)
  - Dataset: [`traceverse-community/food-delivery-evals`](https://huggingface.co/datasets/traceverse-community/food-delivery-evals)
  - Org card: [`traceverse-community/README`](https://huggingface.co/spaces/traceverse-community/README) refreshed.

### Layout note
- The MCP server source and the eval task data are intentionally **not** in this repository. They live on the Hub as the canonical artifacts. To edit them, `hf clone` the relevant repo, change, push.
