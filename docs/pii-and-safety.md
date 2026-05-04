# PII and safety

## TL;DR

- PII redaction is **on by default**. You opt out, never opt in.
- Public TraceMind Space sees your traces if you point your OTLP endpoint at it. Use it for hackathon work; self-host if your traces touch sensitive data.
- The mock MCP server uses **synthetic data only**. It has never seen a real user record.
- Adversarial tasks in the dataset specifically test PII handling — agents that leak fail the eval.

## What gets redacted

`genai-otel-instrument` with `redact_pii=True` (default) redacts these from span attributes and event bodies before export:

- Phone numbers (Indian and international formats)
- Email addresses
- Credit card numbers (Luhn-validated)
- PAN, Aadhaar, and other Indian government IDs
- Common name patterns (best-effort; LLMs are creative)
- Addresses (best-effort)

What's NOT redacted by default: model names, tool names, tool arguments that you explicitly pass through. If you pass a phone number into a tool argument, it goes into the span.

## What this means in practice

When you build an agent with this toolkit:

1. Don't put PII into tool argument names you control. Use stable IDs (`user_id`, `cart_id`) instead.
2. If you must pass PII to a real tool, mark that span attribute as redacted in your tool wrapper.
3. Review your traces in the public viewer before sharing trace links externally. The redaction layer is robust but not magic.

## Public TraceMind: what to expect

The public [TraceMind Space](https://huggingface.co/spaces/MCP-1st-Birthday/TraceMind) is great for:

- Hackathon and demo work where data is synthetic or non-sensitive.
- Sharing trace links with collaborators on open-source projects.
- Quick "is my agent working" sanity checks.

The public Space is **not** appropriate for:

- Production traces from real users.
- Anything regulated (PHI, financial PII at scale, etc.).
- Customer data under any contractual data-handling agreement.

For those cases, self-host TraceMind or use the production-grade companion (see [`enterprise.md`](./enterprise.md)).

## Filing a PII concern

If you notice the redaction layer missing something, file an issue tagged `pii`. We treat these as security-class bugs — patches go out fast.
