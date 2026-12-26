# Purili web search for Open WebUI

Use [Purili's independent search index](https://puri.li/developer/documentation) as an opt-in web search service in [Open WebUI](https://github.com/open-webui/open-webui). This small, dependency-free Python bridge implements Open WebUI's documented [External search provider contract](https://docs.openwebui.com/reference/api/search-provider/). It is maintained on the Purili side, not bundled with or endorsed by Open WebUI.

## Quick start

Requires Python 3.10+ and an existing Open WebUI instance. Run the bridge on the same host as the Open WebUI **backend**:

```sh
python3 bridge.py
```

In Open WebUI, open Admin Settings → Web Search. Enable web search, select `External` as the search engine, and set:

- External Web Search URL: `http://127.0.0.1:8765/search`
- External Web Search API Key: leave blank (loopback only)
- Search Result Count: `3` to start
- Concurrent Requests: `1`

Save, then enable Web Search in a chat. Existing Open WebUI domain filtering and page fetching continue to be handled by Open WebUI. The bridge returns links, titles and snippets rather than entire pages; model inference is separate and may have its own costs.

You can also configure a fresh installation with `ENABLE_WEB_SEARCH=true`, `WEB_SEARCH_ENGINE=external`, `EXTERNAL_WEB_SEARCH_URL=http://127.0.0.1:8765/search` and `WEB_SEARCH_CONCURRENT_REQUESTS=1`. Saved admin settings can override those environment variables.

## Container / separate host

Loopback inside a container is not the host. Run the bridge on an internal network reachable by the Open WebUI backend, with a unique random token and a firewall restricting port 8765 to that backend. For example, on a host with a private interface:

```sh
export PURILI_BRIDGE_TOKEN="$(python3 -c 'import secrets; print(secrets.token_urlsafe(32))')"
python3 bridge.py --host 192.168.1.10 --port 8765
```

Replace `192.168.1.10` with the actual private interface address. In Open WebUI set the external URL to `http://192.168.1.10:8765/search` (or its reachable internal DNS name) and the External Web Search API Key to the same token. Keep the token secret; use HTTPS via a reverse proxy if traffic crosses a network you do not fully trust. Do not expose this reference bridge directly to the internet. Non-loopback binding requires a token of at least 24 characters. No Purili API key is required; the token is solely for the local bridge.

## Verify connectivity

```sh
curl -sS http://127.0.0.1:8765/health
curl -sS http://127.0.0.1:8765/search \
  -H 'Content-Type: application/json' \
  -d '{"query":"independent search engine","count":3}'
```

The second command returns a JSON array with `link`, `title` and `snippet` entries. Send `Authorization: Bearer <your bridge token>` when token protection is enabled. `503` means Purili was temporarily busy; try again later. `502` indicates upstream transport or response failure. A successful empty list means no results were found. Requests are bounded to 20 results and two pages; fewer results may be returned. Keep the request rate modest, especially while Purili is in developer preview.

## Privacy and security

The bridge sends the search text and page number to Purili's HTTPS endpoint, without forwarding your Open WebUI authorization token, identity headers or chat ID. It does not record queries or client IP addresses itself. See [Purili's policy](https://puri.li/privacy) for the actual service's data handling. Open WebUI and any chosen model, proxy and page loader have separate privacy behavior. Treat returned web content as untrusted; keep Open WebUI's URL safety and filtering enabled.

## Verification

The request and response format was checked against Open WebUI `dev` (commit `329d62a72742ea141a49a483709492463d4aaa94`, 2026-12-26). Live HTTP smoke tests returned valid ranked results for counts 3 and 12; an empty request returned HTTP 400. A full Open WebUI UI/model test has not yet been performed. This is a standalone community-side bridge and can be used without changes to Open WebUI's source.
