# Purili - Free Web Search API (No API Key Required)
 
**Purili** is a free, privacy-respecting web search API built on a private search index of **Hundreds of millions of pages** across **10M+ domains**, crawled and ranked by Purili's own crawler - not a wrapper around Google or Bing.
 
The same JSON endpoints that power [puri.li](https://puri.li) are open for developers: **organic web search, autocomplete suggestions, infocards / instant answers, news, favicons, and crawl submission.**
 
> 🧪 **Status:** Experimental developer preview. No API keys, no signup, no cost. Perfect for prototypes, dashboards, browser extensions, and local search tools.
>
> 📖 Full docs: **https://puri.li/developer**
 
---
 
## Why Purili?
 
- ✅ **Free** - no API key, no billing, no signup
- 🔒 **Private** - core search runs on Purili's own index, with no per-query tracking intentionally added
- ⚡ **Fast** - independent index with sub-second latency
- 🧰 **Complete** - search, suggest, spell correction, infocards, news, favicons
- 🔎 **Search operators** - `site:`, `intitle:`, `inurl:`, `filetype:`, exact phrases, and exclusions
- 🌱 **Open to the web** - submit your own site to the crawler
---
 
## Quickstart
 
Base URL: `https://puri.li`
 
### cURL
 
```bash
curl -sS 'https://puri.li/api/search?q=duckduckgo&page=1' | jq
```
 
### JavaScript (fetch)
 
```js
const res = await fetch("https://puri.li/api/search?q=duckduckgo&page=1");
const data = await res.json();
 
for (const result of data.results) {
  console.log(result.title, result.url);
}
```
 
### Python (requests)
 
```python
import requests
 
data = requests.get("https://puri.li/api/search", params={"q": "duckduckgo", "page": 1}).json()
 
for result in data["results"]:
    print(result["title"], result["url"])
```
 
### Sample response
 
```json
{
  "results": [
    {
      "id": "crawled-0-1",
      "title": "DuckDuckGo - Protection. Privacy. Peace of mind.",
      "url": "https://duckduckgo.com/",
      "displayUrl": "duckduckgo.com",
      "description": "The Internet privacy company that empowers you to take control of your personal information online.",
      "favicon": "/api/favicon?host=duckduckgo.com",
      "source": "crawled"
    }
  ],
  "total": 174,
  "timeMs": "0.09",
  "hasNext": true,
  "totalPages": 2,
  "page": 1
}
```
 
---
 
## Endpoints
 
All endpoints are relative to `https://puri.li` and return JSON unless noted.
 
| Endpoint | Method | Description |
|---|---|---|
| `/api/search` | GET / POST | Ranked organic web search results with pagination and spell-correction metadata |
| `/api/suggest` | GET | Cleaned autocomplete suggestions |
| `/api/correct` | GET | Spelling / spacing correction metadata |
| `/api/infocard` | GET | Wikipedia-derived entity cards and instant answers |
| `/api/images` | GET | Image search (currently Wikimedia Commons, proxied) |
| `/api/news` | GET | Cached news feed items |
| `/api/favicon` | GET | Normalized, cached site favicons (returns an image) |
| `/api/crawler-stats` | GET | Live crawler and index counters |
| `/api/submit-site` | GET / POST | Submit a URL as a crawl seed (challenge + rate limited) |
 
### `GET /api/search` - Web search
 
Parameters: `q` (query), `page` (1-based), `exact` (boolean).
 
```
GET /api/search?q=site:duckduckgo.com%20privacy&page=1
```
 
### `POST /api/search` - Search with a JSON body
 
Same response shape as GET; useful when you don't want query text in the URL.
 
```json
{
  "q": "google finance",
  "page": 1,
  "exact": false
}
```
 
### `GET /api/suggest` - Autocomplete
 
```
GET /api/suggest?q=google%20m
```
 
```json
["google maps", "google mail", "google meet", "google my business"]
```
 
Gambling, adult, URL-like, and noisy all-caps suggestions are filtered.
 
### `GET /api/correct` - Query correction
 
```json
{
  "type": "showing",
  "original": "EU webhosting",
  "corrected": "EU web hosting"
}
```
 
`type: "showing"` means the corrected query was already searched. `type: "suggestion"` means clients should render a did-you-mean link.
 
### `GET /api/infocard` - Instant answers & entity cards
 
```
GET /api/infocard?q=capital%20of%20the%20UK
```
 
Returns Wikipedia-derived facts and instant answers when available; `null` means no confident card exists for the query.
 

### `GET /api/news` - News
 
```
GET /api/news?q=technology
```
 
Returns cached news feed items. Optimized for the Purili UI rather than a stable public contract.
 
### `GET /api/favicon` - Favicons
 
```
GET /api/favicon?host=wikipedia.org
```
 
Returns a normalized, long-cached PNG - handy for rendering search results in your own UI.
 
### `GET /api/crawler-stats` - Index statistics
 
```json
{
  "pages_indexed": 39113872,
  "index_size_bytes": 64563604275,
  "queue_depth": 0,
  "estimated_unique_domains": 1117539,
  "pages_per_sec": 273.8
}
```
 
### `GET/POST /api/submit-site` - Add your site to the index
 
Queues public URLs as crawl seeds after a lightweight challenge and rate limit.
 
```json
{
  "url": "https://example.org/",
  "challengeToken": "<challenge token>",
  "challengeAnswer": "12"
}
```
 
---
 
## Search operators
 
Dork-style operators work through the same `/api/search` endpoint as plain text queries:
 
| Operator | Effect |
|---|---|
| `site:example.com` | Restrict results to a host or its subdomains |
| `"exact phrase"` | Require an exact phrase |
| `-term` | Exclude results containing a term |
| `intitle:privacy` | Require a word or phrase in the title |
| `inurl:docs` | Require a word in the URL |
| `filetype:pdf` | Filter by file extension where known |
 
---
 
## Response schema
 
**Search response**
 
| Field | Description |
|---|---|
| `results` | Array of ranked organic results |
| `total` | Estimated reachable result count after filtering and diversification |
| `timeMs` | Frontend + backend search latency (seconds) |
| `hasNext` | Whether the next page is expected to have results |
| `totalPages` | Reachable pagination horizon |
| `page` | Current result page |
| `correction` | Optional showing-results-for / did-you-mean object |
 
**Result object**
 
| Field | Description |
|---|---|
| `id` | Stable enough for rendering; not a permanent document ID |
| `title` | Cleaned result title |
| `url` | Canonical result URL |
| `displayUrl` | Readable host/path for UI breadcrumbs |
| `description` | Cleaned indexed snippet |
| `favicon` | Optional local favicon endpoint URL |
| `source` | Usually `crawled`; can be `generated` for local synthetic results |
 
---
 
## Authentication, rate limits & stability
 
- **Authentication:** none. No public API keys yet - all endpoints are open and experimental.
- **Rate limits:** no formal public quotas yet. Please keep automated use light and cache responses.
- **Stability:** response shapes may change until versioned API routes are introduced. Pin your parsing defensively.
## Privacy
 
Core search and suggestions run on Purili's own index. No per-query tracking is intentionally added.
 
---
 
## Use cases
 
- 🔍 Free search backend for **AI agents, RAG pipelines, and LLM tools**
- 🧩 **Browser extensions** and custom search UIs
- 📊 **Dashboards** and monitoring (via `/api/crawler-stats`)
- 🖥️ **Local / self-hosted search frontends**
- 🤖 Prototyping without paying for a commercial search API
## Integrations

- [Open WebUI](integrations/open-webui/README.md): use Purili as an external web search provider without an API key or changes to Open WebUI.

## Links
 
- 🌐 Search: [puri.li](https://puri.li)
- 📖 Developer docs: [puri.li/developer](https://puri.li/developer)
- ➕ Submit your site: [puri.li](https://puri.li) → Add site
---
 
*Purili is an independent search engine with its own crawler and index. This API is a developer preview - feedback welcome.*

## Additional integrations and examples

- [Browser search providers](integrations/browser-search/README.md): [Firefox add-on](https://addons.mozilla.org/en-US/firefox/addon/purili-search/) (v1.0.0 listed); Chrome manual/local setup (optional, no default change).
- [Offline search-quality evaluation](examples/search-quality-evaluation/README.md): human-labelled precision@k and nDCG@k, with synthetic fixtures and multilingual query examples.
- [Search relevance without hiding failed queries](articles/search-relevance/README.md): runnable offline tutorial with explicitly synthetic examples.
- [A small web evidence retrieval pipeline](examples/evidence-retrieval/README.md) with a standard-library Python example and tests.
- [Dify search tool plugin](https://github.com/Sarcque/purili-dify) (Marketplace review pending).
- [Homepage and Homarr](integrations/homelab/README.md): opt-in custom web search configurations for personal dashboards.
- [Public aggregate search statistics](press/data/2026-12-27/README.md): dated daily and monthly CSV snapshot with methodology.
- [Raycast and Alfred](integrations/desktop-launchers/README.md): optional launcher shortcuts, including an importable Raycast Quicklink.
- [Personal website search form](integrations/personal-site-search/README.md): opt-in external public-web search, no JavaScript.
