"""Check the public Privacy Tor Onion MCP with Python 3.10+ and no dependencies."""
import http.client
import json
from itertools import count

requests = count(1)
server = http.client.HTTPSConnection("bestagent-ai.com", timeout=30)
headers = {"Accept": "application/json, text/event-stream", "Content-Type": "application/json"}


def request(method, params, notify=False):
    message = {"jsonrpc": "2.0", "method": method, "params": params}
    if not notify:
        message["id"] = next(requests)
    server.request("POST", "/privacy-mcp/mcp", json.dumps(message), headers)
    response = server.getresponse()
    data = response.read()
    if not 200 <= response.status < 300:
        raise RuntimeError(f"Unexpected HTTP {response.status}")
    if notify:
        return
    result = json.loads(data)
    if result.get("id") != message["id"] or "error" in result:
        raise RuntimeError(result.get("error", "Unexpected response"))
    return result["result"]


def main():
    info = request("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                  "clientInfo": {"name": "privacy-tor-onion-example", "version": "1.0.0"}})
    headers["MCP-Protocol-Version"] = info["protocolVersion"]
    request("notifications/initialized", {}, notify=True)
    tools = request("tools/list", {})["tools"]
    assert all(t["annotations"]["readOnlyHint"] for t in tools)
    print(info["serverInfo"]["name"], info["serverInfo"]["version"], len(tools), "tools")
    assert info['serverInfo']['name'] == 'Privacy Tor Onion MCP'
    assert len(tools) == 6

    def call(name, **args):
        result = request("tools/call", {"name": name, "arguments": args})
        if result.get("isError"):
            raise RuntimeError(f"Tool failed: {name}")
        return result.get("structuredContent") or json.loads(result["content"][0]["text"])

    status = call("tor_status")
    records = call("onion_directory", limit=20)
    assert records["total"] == status["verified_sites"]
    print("Snapshot", status["release"], status["verified_sites"], "sites,", status["pages"], "pages")
    result = call("tor_search", query="Proton Mail")["results"][0]
    assert result["id"] == "proton"
    print(result["name"], result["source"])
    assert call("tor_verify", address=result["onion"])["verified"]
    assert not call("tor_verify", address="bad.onion")["verified"]
    assert not call("tor_verify", address=result["onion"].rstrip("/")+".example")["verified"]
    assert call("tor_search", query="почта")["count"] >= 1
    assert call("tor_search", query="Debian manuals")["count"] >= 1
    assert call("tor_search", query="history")["results"][0]["matches"]
    assert call("tor_metrics")["relay"]["mean_daily_users"] > 0
    advice = call("privacy_check", using_tor_browser=False, source_checked=False,
                  signed_into_personal_account=True)
    assert len(advice["observations"]) == 3
    print("All six tools responded as expected.")


if __name__ == "__main__":
    try:
        main()
    finally:
        server.close()
