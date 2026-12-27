# Public search-request data — 27 December 2026

Captured from [Purili's public statistics API](https://puri.li/api/crawler-stats) at **2026-12-27T07:37:47 UTC**. This is a first-party historical snapshot, not an independent measurement.

- [Daily CSV](daily-search-requests.csv): 174 consecutive reported dates, 2026-07-07 through 2026-12-27.
- [Monthly CSV](monthly-search-requests.csv): totals calculated by summing the daily CSV, with observed versus calendar days and coverage labels.
- [Metadata](metadata.json): capture time, source and public index counters.

December's running total was **17,354,934 search requests**, including 385,491 on the incomplete latest reported day. November had 1,106,307. Excluding the latest day, December 1–26 summed to 16,969,443.

## Interpretation

These are aggregate search requests, not unique visitors, engagement, human-only searches, or market share. Automated requests may be included. July starts on the seventh and is incomplete; December is in progress. Day boundaries are as labeled by the source API. Historical counters may be revised. No traffic source or growth cause is implied.

The API reports 440,222,262 indexed pages and approximately 12,577,779 domains; the API also reports the underlying stats file age of 111 hours. These index counts therefore should not be represented as a fresh crawl at capture time. The domain count is an estimate.

## Reproduce the aggregation

The CSV has one row per reported date. For each calendar month, sum the `search_requests` column; check observed dates against the number of calendar days. Treat the latest reported date as provisional. For example, with Python's standard library:

```python
import csv
from collections import Counter

totals = Counter()
with open("daily-search-requests.csv", newline="") as file:
    for row in csv.DictReader(file):
        totals[row["day"][:7]] += int(row["search_requests"])
print(dict(sorted(totals.items())))
```

Source: [Purili public statistics](https://puri.li/stats). Please preserve the capture date and distinguish this first-party data from independent research. The public counters contain no individual search queries or user records in this export.
