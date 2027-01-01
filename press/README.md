# Purili — press and research facts

**Snapshot: 26 December 2026, 10:50 UTC** · [Live statistics](https://puri.li/stats) · Editorial contact: [hello@puri.li](mailto:hello@puri.li)

**Newer data:** [December 2026 month-close snapshot, captured 1 January 2027](./data/2027-01-01/). The fact sheet below is preserved as the original 26 December snapshot.

## In brief

Purili (https://puri.li) is an independently operated search engine that crawls public websites and builds its own searchable web index. Its core organic results are not supplied by an upstream commercial search API. Search is free for personal use, without requiring an account; advertising and user profiling are not part of the service.

## The numbers

| Metric | Count | Period |
| --- | ---: | --- |
| Indexed web pages | 440,222,262 | Snapshot, 26 Dec 2026 |
| Estimated indexed domains | 12,577,779 | Snapshot, 26 Dec 2026 |
| Search requests | 300,259 | October 2026 |
| Search requests | 1,106,307 | November 2026 |
| Search requests | 16,254,514 | December 2026 to 10:50 UTC, 26 Dec (incomplete month) |
| Search requests | 1,505,766 | 25 Dec 2026 |

December's running total was already 14.7 times November's full-month total at the snapshot. These are aggregate search requests, not unique visitors or active users; automated requests may be included. The domain figure is an estimate, not an exact census. The source of traffic growth is not established by these figures.

Source: [Purili's public statistics](https://puri.li/stats), first-party reported counters. Live numbers change; quote the date and time whenever using this historical snapshot.

[Download the growth chart (SVG)](./search-growth-2026-12-26.svg) · For editorial use, preserve the snapshot date and source.

![Monthly search request chart showing October, November, and incomplete December totals.](./search-growth-2026-12-26.svg)

## How the web index works

- Crawling: a Rust-based crawler follows links and gathers pages from the public web.
- Index and ranking: Tantivy full-text index and BM25 relevance scoring, as described in the [technical overview](https://puri.li/about).
- Serving: an Axum HTTP API and a Next.js web interface. Core web search uses the independently built index. Some optional features, such as image results, use other data sources.
- Developers can use the documented public search API and retrieve stored text for indexed URLs without an API key. Stored text may be incomplete or out of date; it is not live browsing. The service has no guaranteed uptime, and the published terms currently limit use to personal, non-commercial purposes.

[API documentation](https://puri.li/developer/documentation) · [Crawler information and opt-out](https://puri.li/bot) · [Terms of use](https://puri.li/terms)

## Privacy

No account is required for searching. Purili's [privacy policy](https://puri.li/privacy) describes aggregate daily counts and no search history tied to users, no profiling or advertising trackers, and standard security access logs containing IP, path and time retained for up to seven days. The separate [Why Purili page](https://puri.li/why) describes 24-hour IP-log rotation; these statements should be clarified with Purili before reporting a more specific retention limit. Optional accounts and sync have separate provisions in the privacy policy.

## Try it yourself

- [Search the web](https://puri.li/)
- [Search Mozilla's public website for Firefox](https://puri.li/search?q=site%3Amozilla.org+firefox)
- [View the public index and search counters](https://puri.li/stats)
- [Try the API and examples](https://puri.li/developer)

This fact sheet was prepared by Purili's project team, not an independent evaluator. For editorial questions, technical interviews or clarification, contact [hello@puri.li](mailto:hello@puri.li). Independent testing and critical coverage are welcome.

## Downloadable data

[Daily and monthly search-request CSVs, 27 December 2026](./data/2026-12-27/) — a separate dated snapshot with source, coverage labels and reproduction instructions. The fact sheet above remains the 26 December snapshot.
