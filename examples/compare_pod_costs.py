"""Fetch live US print-on-demand supplier costs from BestPrintOnDemand (no API key required)."""
import json
import urllib.request

MCP_URL = "https://bestprintondemand.co/mcp"

def call_tool(name: str, arguments: dict) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": name, "arguments": arguments},
    }
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))

if __name__ == "__main__":
    print(json.dumps(call_tool("find_products", {"query": "hoodie"}), indent=2)[:1200])
