# Food Delivery Agents

> **Reference agents, eval suite, and a working MCP server for the food / grocery / dineout surfaces — open source, fully traced, leaderboard-ready.**

Build an LLM agent that orders food, fills a grocery cart, or books a table. Get observability and a public eval rank as a free side effect.

---

## The triplet

This is one of three repositories that ship together. They are independent — use whichever you need.

| What | Where | What it gives you |
|---|---|---|
| **Reference agents + docs** *(this repo)* | [`traceverse-community/food-delivery-agents`](https://github.com/traceverse-community/food-delivery-agents) | Reference agents wired with [`genai-otel-instrument`](https://github.com/Mandark-droid/genai_otel_instrument), architecture docs, observability primer, leaderboard CI. |
| **Working MCP server** | [`traceverse-community/food-delivery-mcp`](https://huggingface.co/spaces/traceverse-community/food-delivery-mcp) | A live Gradio-hosted MCP server covering food / grocery / dineout surfaces with synthetic-but-realistic data. Use it now, no API key needed. |
| **Eval suite** | [`traceverse-community/food-delivery-evals`](https://huggingface.co/datasets/traceverse-community/food-delivery-evals) | A SmolTrace-compatible task dataset — single-step, multi-step, and adversarial tasks across all three surfaces. |

---

## 30-second quick start

```bash
git clone https://github.com/traceverse-community/food-delivery-agents
cd food-delivery-agents/examples
pip install -r requirements.txt

# Point at the public MCP server hosted on HF — no local server needed.
export MCP_FOOD_URL="https://traceverse-community-food-delivery-mcp.hf.space/gradio_api"
python 01_zero_to_traced.py
```

Every LLM call and tool call is now traced. Open the [public TraceMind viewer](https://huggingface.co/spaces/MCP-1st-Birthday/TraceMind) and paste your trace ID.

To evaluate your agent against the dataset:

```bash
pip install smoltrace
python -m smoltrace eval \
    --agent ./examples/01_zero_to_traced.py \
    --dataset traceverse-community/food-delivery-evals
```

---

## When you graduate to a real provider

```bash
# Replace the public MCP URL with your prod endpoint. Nothing else changes.
export MCP_FOOD_URL="https://api.your-provider.example/food"
export MCP_FOOD_API_KEY="..."
python 01_zero_to_traced.py
```

We aim for payload shape parity between the public MCP server and real food-delivery providers. When divergences are confirmed, the diff is tracked in [`docs/swiggy-mapping.md`](./docs/swiggy-mapping.md).

---

## What's in this repo

```
food-delivery-agents/
├── examples/                  # reference agents you can run today
│   ├── 01_zero_to_traced.py   # minimal traced agent
│   ├── community/             # PR submissions land here
│   └── README.md
├── docs/
│   ├── architecture.md        # how the triplet composes
│   ├── observability-101.md   # traces and OTel for newcomers
│   ├── pii-and-safety.md      # default redaction rules
│   ├── swiggy-mapping.md      # divergence tracker for real provider specs
│   └── enterprise.md          # production-grade companion
└── .github/
    └── workflows/leaderboard.yml   # automated PR-driven leaderboard submission
```

The MCP server source and the eval task data live on the Hub (Space and Dataset, respectively) — they are the canonical homes for those artifacts. To edit them, `hf clone` the relevant repo, change, push.

---

## Documentation

- [Architecture](./docs/architecture.md) — how the triplet composes.
- [Observability 101](./docs/observability-101.md) — traces and OTel for newcomers.
- [PII and safety](./docs/pii-and-safety.md) — defaults, opt-outs, what redaction covers.
- [MCP spec mapping](./docs/swiggy-mapping.md) — divergence tracker for real provider specs.
- [Production-grade companion](./docs/enterprise.md) — for regulated / on-prem deployments.

---

## License

Apache 2.0. See [LICENSE](./LICENSE).

## Contributing

PRs welcome. See [CONTRIBUTING.md](./CONTRIBUTING.md). No CLA.

## Powered by

[`genai-otel-instrument`](https://github.com/Mandark-droid/genai_otel_instrument) · [SmolTrace](https://github.com/Mandark-droid/SMOLTRACE) · [TraceMind](https://huggingface.co/spaces/MCP-1st-Birthday/TraceMind) · [TraceMind MCP Server](https://huggingface.co/spaces/MCP-1st-Birthday/TraceMind-mcp-server)

Maintained by the [TraceVerse Community](https://huggingface.co/traceverse-community).
