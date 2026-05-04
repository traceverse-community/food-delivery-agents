"""Render PR comment body from eval-result.json.

Usage:
    python render_comment.py <input.json> <output.md>

Used by .github/workflows/leaderboard.yml. Kept as a separate script so the
workflow does not rely on inline ${{ github.event.* }} interpolation in run blocks.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("usage: render_comment.py <input.json> <output.md>")
    in_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2])

    result = json.loads(in_path.read_text())
    body = (
        "## Leaderboard result\n\n"
        f"- success rate: **{result.get('success_rate')}**\n"
        f"- cost (INR): {result.get('total_cost_inr')}\n"
        f"- avg latency: {result.get('avg_latency_ms')} ms\n"
        f"- tool calls: {result.get('tool_calls')}\n\n"
        "See full leaderboard: https://huggingface.co/spaces/traceverse-community/leaderboard\n"
    )
    out_path.write_text(body)
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
