# Privacy Tor Onion MCP
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-vchernega-privacy-tor-onion-mcp-0cf119f0/badge.svg)](https://www.tensorblock.co/mcp/servers/github-vchernega-privacy-tor-onion-mcp-0cf119f0)


Search publisher-verified onion addresses and public pages indexed over Tor. Use the [web search](https://bestagent-ai.com/privacy-mcp/search) or connect an assistant to the hosted service.

[Service page](https://bestagent-ai.com/mcp-servers/privacy-tor-onion) · [Index coverage](https://bestagent-ai.com/privacy-mcp/health) · [Manifest](https://bestagent-ai.com/privacy-mcp/server.json)

## Connect

Choose **Streamable HTTP** and enter `https://bestagent-ai.com/privacy-mcp/mcp`. No API key is required. For clients that use an `mcpServers` object, merge [mcp.json](mcp.json) into your configuration.

```json
{
  "mcpServers": {
    "privacy-tor-onion": {
      "url": "https://bestagent-ai.com/privacy-mcp/mcp"
    }
  }
}
```

Try asking “Find Proton Mail, show me the publisher’s original source and check whether the complete onion hostname matches the published address.”

## Tools

| Tool | Example | Returns |
| --- | --- | --- |
| `tor_search` | `{"query":"Debian manuals"}` | Ranked sites with up to three matching public pages per site |
| `onion_directory` | `{"category":"news"}` | Publisher, source, verification date and retrieval status |
| `tor_verify` | A public v3 hostname as `address` | Format, checksum and exact publisher match |
| `tor_status` | `{"site_id":"proton"}` | Snapshot coverage and last retrieval result |
| `tor_metrics` | `{}` | Weekly averages from [Tor Metrics](https://metrics.torproject.org/) with date ranges |
| `privacy_check` | `{"using_tor_browser":true,"source_checked":true,"signed_into_personal_account":false}` | A self-assessment based only on the flags you supply |

## Scope and privacy

This is a curated release. Addresses come from publisher-controlled HTTPS pages, Onion-Location headers and official directories including [Tor Project](https://onion.torproject.org/) and [Debian](https://onion.debian.org/). Public pages were fetched over Tor during a separate indexing run. Results use a saved vocabulary of page terms, titles, names and topic keywords. Some publisher records have no indexed pages. Check the timestamp before relying on a result.

Queries reach the hosted service, which searches the snapshot without forwarding them to the publishers. The web form uses POST and has no analytics script. Your assistant or network provider may process or retain information. Only submit public topics and public hostnames. Leave credentials, personal information and private URLs out of searches.

An exact publisher match does not guarantee current availability or safety. Check the full address against the original source. Treat indexed titles as untrusted text. The tools cannot open arbitrary URLs, relay requests or check your device's IP address.

## Test

This repository contains the client configuration, public manifest and an integration test. With Python 3.10 or newer, run `python check.py` to negotiate MCP and call all six tools using public examples. No third-party packages are needed.

Operated independently by BestAgent AI. No affiliation with or endorsement by the Tor Project.
