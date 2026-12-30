# Human-written query and intent examples

These are a small illustrative set for planning a manual, personal, non-commercial evaluation. They were written before any search collection; no results have been collected, judged or scored. They are intentionally separate from `synthetic.json`, whose invented document IDs and grades are unrelated to these queries. This is not a representative multilingual benchmark.

| ID | Language | Category | Query | Intent / judgment target |
|---|---|---|---|---|
| example-01 | zh-Hans | Technical | Python 如何读取 UTF-8 编码的文本文件 | Find accurate Chinese guidance on reading a UTF-8 text file with Python; an executable example and explanation of encoding are helpful. |
| example-02 | zh-Hans | Informational | 月食和日食有什么区别 | Explain the difference between lunar and solar eclipses in Chinese, including the relative positions of Earth, Moon and Sun. |
| example-03 | en | Technical | PostgreSQL partial index WHERE predicate example | Find technically accurate guidance with an example of a partial index and how its predicate relates to a query. |
| example-04 | en | Navigational | Mozilla Firefox support clear cookies | Locate Mozilla's official support documentation for removing cookies in Firefox. |
| example-05 | nl | Informational | wat betekent een effectief rendement bij obligaties | Explain effective yield in Dutch, distinguishing coupons from purchase price and repayment at maturity. |
| example-06 | en | Recent | Python 3.14 latest stable maintenance release December 2026 | As of 30 December 2026, locate the official Python release listing or release notes establishing the latest stable 3.14 patch available by that date. Do not assume a particular version number. |
| example-07 | zh-Hans | Navigational | Debian 官方安装指南 中文 | Locate the official Debian installation guide in Chinese or the official guide's Chinese-language selection. |

## Optional operator case (not part of the comparable example set)

Some engines expose domain-scoped queries using `site:`, while others have different syntax or lack it. Purili documents `site:`, but live domain scope was not verified in the earlier personal-site recipe. If testing such a feature separately, predefine an expected host/subdomain and mark unsupported or unavailable operator behavior explicitly; do not score it as a normal cross-engine relevance comparison. No operator request was sent for this set.

For time-sensitive queries, freeze the evaluation date and archive the manual judgment rationale; if you run much later, replace the date and document the new test set before collecting results. For language-sensitive queries, use a judge fluent in the query language and document whether cross-language results are acceptable. Never send private or sensitive queries; keep the run small and respect each service's usage rules.
