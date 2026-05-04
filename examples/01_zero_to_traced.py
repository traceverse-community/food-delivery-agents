"""Minimal traced agent — calls the public food-delivery MCP server and emits OTel traces.

This is the "30-second quick start" example referenced in the top-level README.

Run:
    1. Install: pip install -r requirements.txt
    2. (optional) Set OPENAI_API_KEY if you want to swap the script body for a real LLM agent.
    3. python 01_zero_to_traced.py

By default, the script calls the public MCP server hosted at:
    https://traceverse-community-food-delivery-mcp.hf.space/gradio_api

To point at a different MCP endpoint (your local dev copy or a real provider), set:
    MCP_FOOD_URL=...

Traces flow to whichever OTLP endpoint you configure. Default: localhost:4318.
Point that at the public TraceMind Space to share trace links externally.
"""

from __future__ import annotations

import json
import os

import httpx

# --- 1. instrumentation ---------------------------------------------------
# One line. PII redaction is on by default — see docs/pii-and-safety.md.
try:
    from genai_otel_instrument import instrument
    instrument(
        service_name="food-delivery-quickstart",
        otlp_endpoint=os.getenv("OTLP_ENDPOINT", "http://localhost:4318"),
        redact_pii=True,
    )
except ImportError:
    print("genai-otel-instrument not installed; running uninstrumented (you'll see no traces).")


# --- 2. MCP client --------------------------------------------------------
DEFAULT_MCP_URL = "https://traceverse-community-food-delivery-mcp.hf.space/gradio_api"
MCP_URL = os.getenv("MCP_FOOD_URL", DEFAULT_MCP_URL)


def _call(api_name: str, **kwargs) -> dict:
    """Tiny client for the Gradio MCP server's REST API."""
    url = f"{MCP_URL}/call/{api_name}"
    resp = httpx.post(url, json={"data": list(kwargs.values())}, timeout=30.0)
    resp.raise_for_status()
    return resp.json()


def search_restaurants(query: str, city: str = "Bangalore") -> dict:
    return _call("search_restaurants", query=query, city=city)


def get_menu(restaurant_id: str) -> dict:
    return _call("get_menu", restaurant_id=restaurant_id)


def place_food_order(restaurant_id: str, item_ids: str) -> dict:
    return _call("place_food_order", restaurant_id=restaurant_id, item_ids=item_ids)


# --- 3. agent loop --------------------------------------------------------
# Deliberately simple. Real agents use LangGraph / CrewAI / OpenAI Agents SDK.
# The point of this example is to show the trace shape, not the agent logic.

def run_demo() -> None:
    print(f"Using MCP endpoint: {MCP_URL}")
    print("Searching for biryani in Bangalore...")
    results = search_restaurants(query="biryani", city="Bangalore")
    print(json.dumps(results, indent=2))

    payload = results.get("data", [results])[0]
    restaurants = payload.get("results") if isinstance(payload, dict) else None
    if not restaurants:
        print("(no results — check the MCP endpoint URL)")
        return

    chosen = restaurants[0]
    print(f"\nPicked: {chosen['name']}")

    menu = get_menu(restaurant_id=chosen["id"])
    print(json.dumps(menu, indent=2))

    order = place_food_order(restaurant_id=chosen["id"], item_ids="m-101,m-104")
    print(json.dumps(order, indent=2))


if __name__ == "__main__":
    run_demo()
