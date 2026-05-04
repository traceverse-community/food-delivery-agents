# MCP spec mapping

When a public production MCP provider's spec is published, the diff against our mock surface lives here.

## Status: pending real spec

The mock MCP server in [`../mock-mcp/`](../mock-mcp/) uses *plausibly-shaped* tool signatures and JSON payloads inferred from common food-delivery / grocery / dineout API patterns. The intent is shape parity, not exact replication, until a real spec is available.

## What we'll publish here when a real spec lands

For each real provider (e.g., a food-delivery MCP):

- **Tool name mapping** — which mock tool corresponds to which real tool, and what was renamed.
- **Field-level diff** — every payload field that's named differently or structured differently in the real surface.
- **Behavioral differences** — pagination, rate limits, error response shapes, auth model.
- **Migration patch** — exact code changes needed in `mock-mcp/tools/*.py` to align.

## Contributing a mapping

If you've been approved into a real provider's MCP program and you have visibility into their published spec, **do not** paste their proprietary spec here. Instead, file an issue describing the divergences you've observed and we'll work through what can be published openly versus what builders should learn directly from the provider.
