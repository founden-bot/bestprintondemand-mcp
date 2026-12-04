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
        raw = resp.read().decode("utf-8")
        if "text/event-stream" in (resp.headers.get("Content-Type") or ""):
            for line in raw.splitlines():
                if line.startswith("data: "):
                    return json.loads(line[6:])
        return json.loads(raw)


if __name__ == "__main__":
    result = call_tool("find_products", {"query": "hoodie"})
    for item in result.get("result", {}).get("content", []):
        if item.get("type") == "text":
            print(item["text"])
