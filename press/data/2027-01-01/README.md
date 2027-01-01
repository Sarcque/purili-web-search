# Public search-request data — December 2026 close

Captured from [Purili's public statistics API](https://puri.li/api/crawler-stats) at **2027-01-01T07:37:51 UTC**. The first-party API already reported 1 January; that incomplete date is excluded from all files. Earlier reported dates are treated as closed for this snapshot, not immutable.

- [Daily CSV](daily-search-requests.csv): 178 consecutive reported dates, 7 July through 31 December 2026.
- [Monthly CSV](monthly-search-requests.csv): calendar-month sums and coverage labels.
- [Metadata](metadata.json): source, capture time, inclusion rule and public index counters.
- [Earlier snapshot, 27 December](../2026-12-27/): retained unchanged for comparison.

## December results

| Metric | Value |
| --- | ---: |
| December 2026 search requests | 21,143,440 |
| November 2026 search requests | 1,106,307 |
| December / November | 19.11× |
| December daily median | 596,833 |
| Highest reported day (24 December) | 1,799,968 |
| 29 December | 1,384,195 |
| 30 December | 131,068 |
| 31 December | 125,118 |

A sharp decline is visible after 29 December. The mean for 30–31 December (128,093) was about 90.4% below the mean for 20–29 December. The API does not identify which clients, interfaces or integrations generated the requests, nor establish the reason for the decline or the preceding growth.

Compared with the 27 December snapshot, the incomplete 27 December row has changed from 385,491 to 1,236,800; the earlier 173 reported dates match exactly in this capture.

## Interpretation

These are aggregate search requests, not unique visitors, active users, human-only searches, engagement or market share. Automated requests may be included. July starts on the seventh and is incomplete; August through December have a row for every calendar day. Day boundaries follow the source API's date labels. Historical counters may be revised.

The source returned 440,222,262 indexed pages and approximately 12,577,779 estimated domains. Its reported stats-file age was 830,419 seconds (about 231 hours), so these figures are not a fresh measurement of current index size.

## Reproduce the aggregation

Use Python's standard library in the snapshot directory:

```python
import csv
from collections import Counter

totals = Counter()
with open("daily-search-requests.csv", newline="") as file:
    for row in csv.DictReader(file):
        totals[row["day"][:7]] += int(row["search_requests"])
print(dict(sorted(totals.items())))
```

Source: [Purili public statistics](https://puri.li/stats). Preserve the source and capture date, distinguish requests from users, and treat this as first-party reporting rather than independent research. The published export contains only daily counts and aggregate index metadata.
