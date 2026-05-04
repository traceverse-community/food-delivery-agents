# Observability 101 for agent builders

If you've never worked with traces before, here's the 5-minute version.

## What's a trace?

A **trace** is the record of one logical operation across all the steps it took. For an agent, that means: one user query → all the LLM calls and tool calls it triggered → the final response.

A trace is made of **spans**. Each span is one unit of work — an LLM call, a tool call, an HTTP request. Spans nest: a tool call span lives inside its parent agent-step span.

## Why you care

Without traces, you debug agents by reading print statements and praying. With traces:

- You see *exactly* which LLM call cost ₹2.40 and which one cost ₹0.04.
- You see when your agent looped 12 times before giving up.
- You see which tool call timed out and which returned garbage.
- You compare two prompts side-by-side on the same task.

## OTel in 60 seconds

OpenTelemetry (OTel) is the open standard for traces, metrics, and logs. It has three pieces:

1. **Instrumentation** — code that creates spans. `genai-otel-instrument` does this for you for any GenAI agent.
2. **Exporter** — sends spans somewhere. Default destination: an **OTLP endpoint** (HTTP or gRPC).
3. **Backend** — receives spans and shows them. TraceMind is one. Jaeger, Tempo, Honeycomb, Datadog all work too.

You configure (1) in code. (2) and (3) are env vars or settings. You don't write OTel code by hand — the library does it.

## The minimum useful setup

```python
from genai_otel_instrument import instrument

instrument(
    service_name="my-agent",                    # how it shows up in the UI
    otlp_endpoint="http://localhost:4318",      # local collector, or TraceMind Space
    redact_pii=True,                            # default; see docs/pii-and-safety.md
)
```

That's it. Run your agent. Open the trace viewer.

## Reading a trace

You'll see:

- **Span tree** — agent step → LLM call (model, tokens, cost) → tool call (name, args, response) → next agent step.
- **Duration bars** — find the slow ones. They're the bottleneck.
- **Span attributes** — model name, prompt token count, completion tokens, cost (in INR if configured), error status.

## What to look for first

1. **Total cost.** Add up the cost across all spans. Surprised? You're not alone.
2. **Slowest LLM call.** Always investigate. Often a prompt that's bloated, or a model overkill for the task.
3. **Tool call errors.** If your agent silently retries a failing tool, you'll spot it here.
4. **Loops.** Same span name repeating? Your agent is stuck.
