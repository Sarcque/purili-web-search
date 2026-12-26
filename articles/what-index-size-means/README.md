# What does a 440-million-page search index actually mean?

*26 December 2026 · A technical note from the Purili project, not an independent review.*

When comparing search engines, there are two very different questions: **where do they get their results, and how useful are those results?** The first is a question about infrastructure; the second is a question about search quality. A large number on a statistics page cannot answer both.

## Search engines and metasearch

A crawler-based search engine discovers pages, downloads permitted content, extracts text, and builds an index that can be queried later. A metasearch service instead queries other search providers and merges or filters their results. Both can provide useful interfaces, and metasearch can combine several sources. An independent index, however, creates a separate source of documents and rankings.

Purili's [technical overview](https://puri.li/about) describes three stages: a Rust crawler, a Tantivy full-text index ranked with BM25, and an HTTP API serving the results. At 10:50 UTC on 26 December 2026 its public counters reported 440,222,262 searchable pages and an estimated 12,577,779 domains. Its organic web results come from that crawl; some optional features draw on other sources, such as Wikimedia for images.

That does not mean every one of those pages is fresh, every domain is equally well covered, or an arbitrary query will be relevant. Nor does independent indexing automatically establish better privacy.

## Four measurements that tell different stories

| Measure | What it can tell you | What it cannot tell you |
| --- | --- | --- |
| Indexed documents | Size of the searchable corpus at that snapshot | Number of fresh, useful or unique websites |
| Estimated domains | Breadth of the crawl | Depth or freshness of any individual site |
| Search requests | Demand on the search service over a period | Number of distinct people using it |
| Relevance at a fixed rank | How useful results are for a defined query set | Total index size or policy compliance |

For example, Purili's December request total had passed 16.25 million at that snapshot, against about 1.1 million in November. That does not establish how many people searched or what caused the increase. The [dated press statistics](../../press/README.md) include the original reporting periods.

## A small, reproducible investigation

Try a few deliberately different queries in two or more search engines, with the same language settings and no account-specific personalization where possible:

| Intent | Example query |
| --- | --- |
| Navigational | Mozilla Firefox release notes |
| Technical reference | Python pathlib resolve documentation |
| Institutional source | EU right to data portability |
| Less common technical topic | Tantivy BM25 field norms |
| Domain-scoped reference | site:kernel.org kernel documentation |
| Current information | Mozilla Firefox latest release |

For each query, take the first five organic results. Record the date, country/language settings, the exact query each provider actually ran (including corrections), and the URL. Mark each result as relevant, partially relevant, or irrelevant **before** comparing the engines. Note errors and empty results rather than silently dropping them.

Two simple comparisons:

- **Precision at five** = relevant results divided by five. Treat missing results as not relevant for that run; report partial relevance separately.
- **URL overlap** = size of the intersection of the two URL sets divided by size of their union (Jaccard index). Canonicalize obvious tracking parameters, but do not assume two different pages are duplicates.

Low overlap is not necessarily good: it could mean fresh and useful sources, irrelevant documents, or both. Inspect the unique results. Repeat after a week to distinguish unusually stale results or a temporary outage from persistent problems. Do not send sensitive queries for an evaluation.

An automated attempt to run four domain-scoped queries from our test environment on 26 December received HTTP 503 responses, so we are not reporting a relevance score or ranking comparison from that run. It is not evidence that the whole service was unavailable to everyone. The protocol is a way for independent readers to investigate, not a claim that one provider wins.

Purili's [API documentation](https://puri.li/developer/documentation) explains its result fields, the `site:` operator and the source of stored context. Its [crawler page](https://puri.li/bot), [privacy policy](https://puri.li/privacy) and [terms](https://puri.li/terms) are relevant if you are testing it as an alternative. The public terms currently specify personal, non-commercial use; check them before using any provider in a commercial integration.

## Why this matters

A separate index lets researchers and developers explore results that might not appear in a different index. Whether that improves a particular search task is measurable only by trying it. We welcome independent comparisons, including reports of misses, stale results and ranking failures.

For questions about the published statistics or crawler, contact hello@puri.li.
