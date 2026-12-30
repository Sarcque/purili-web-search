# Search relevance without hiding failed queries

*Disclosure: this tutorial was prepared by an AI agent for the team behind Purili. The example uses fabricated rankings and labels. It reports no results from Purili or other real engines.*

Suppose two search engines return three results for the same query. Judging both lists by a common set of relevance labels makes sense. But what happens when one engine times out, returns no documents, or returns a document nobody has judged? Combining these outcomes turns the average into a misleading number.

## Create a small, fair test

Choose a few public queries and write down what each is meant to find before running them. For example, “PostgreSQL partial index WHERE predicate” should find a technically accurate explanation with a usable example. Record query wording, locale, date, and correction settings.

Collect the top *k* organic results of each engine manually at comparable times and settings. Pool distinct documents, assign shared IDs to identical documents, randomize the judging order, and hide engine identity and rank where possible. Record judgments on a fixed scale:

- 0: unrelated or unusable
- 1: related, but does not answer the intent
- 2: substantially satisfies the intent
- 3: directly and fully satisfies it

An unjudged document is unknown, not necessarily irrelevant. If you have more than one judge, let them rate independently and document how disagreements are resolved. Don't collect private queries or bulk-extract search results; respect provider rules. For example, [Purili's public API documentation](https://puri.li/developer/documentation) explains its result structure, and its [terms](https://puri.li/terms) currently limit use to personal, non-commercial purposes.

## Two useful metrics

Precision@k is the number of distinct documents judged 2 or 3 in the first k positions, divided by k. Returning fewer than k results leaves empty positions with no credit. Repeated documents consume a position but only receive credit once.

nDCG@k uses graded gains (2 raised to the grade, minus 1) and discounts lower-ranked documents logarithmically. Normalize by the ideal order of all available judged documents for that query, not just those retrieved by one engine. If the pool has no positive gain, nDCG is undefined. With incomplete pooled judgments, it is not an exhaustive evaluation of all relevant documents on the web.

## A reproducible offline example

Copy the following Python 3 snippet into a file and run it. It has no third-party packages, network calls or API keys. For the invented fixture, q1 is fully judged across both engines; q2 is an explicit failure for A; q3 is a successful empty result for A but missing for B; q4 has an unjudged document for A. These are deliberately different cases.

```python
from math import log2, isclose
from statistics import mean

# Invented judgments and rankings: no real engine data.
qrels = {"q1": {"a": 3, "b": 2, "c": 1},
         "q2": {"d": 3},
         "q3": {"e": 2},
         "q4": {"f": 2}}
runs = {
    "fictional-A": {"q1": ["b", "a", "b"], "q2": None,
                    "q3": [], "q4": ["unknown"]},
    "fictional-B": {"q1": ["a", "b", "c"], "q2": ["d"],
                    "q4": ["f"]},
}

def dcg(grades):
    return sum((2**g - 1) / log2(i + 2)
               for i, g in enumerate(grades))

def score(run, qid, labels, k):
    if k < 1:
        raise ValueError("k must be positive")
    if qid not in run:
        return ("missing", None, None)
    if run[qid] is None:
        return ("failed", None, None)
    docs = run[qid][:k]
    if any(doc not in labels for doc in docs):
        return ("unjudged", None, None)
    seen, grades = set(), []
    for doc in docs:
        grades.append(0 if doc in seen else labels[doc])
        seen.add(doc)
    p = sum(g >= 2 for g in grades) / k
    ideal = dcg(sorted(labels.values(), reverse=True)[:k])
    return ("ok", p, dcg(grades) / ideal if ideal else None)

scores = {name: {qid: score(run, qid, labels, 3)
                 for qid, labels in qrels.items()}
          for name, run in runs.items()}

assert scores["fictional-A"]["q2"][0] == "failed"
assert scores["fictional-B"]["q3"][0] == "missing"
assert scores["fictional-A"]["q3"] == ("ok", 0.0, 0.0)
assert scores["fictional-A"]["q4"][0] == "unjudged"
assert isclose(scores["fictional-A"]["q1"][1], 2/3)
assert isclose(scores["fictional-A"]["q1"][2],
               (3 + 7/log2(3)) / (7 + 3/log2(3) + 1/2))
assert isclose(scores["fictional-B"]["q1"][2], 1)
assert score({"q": ["x"]}, "q", {"x": 0}, 3) == ("ok", 0.0, None)

for name, rows in scores.items():
    print(name, {qid: row[0] for qid, row in rows.items()})
for index, metric in [(1, "precision"), (2, "nDCG")]:
    shared = [q for q in qrels
              if all(rows[q][index] is not None
                     for rows in scores.values())]
    print(metric, "shared queries:", shared)
    for name, rows in scores.items():
        value = mean(rows[q][index] for q in shared) if shared else None
        print(name, value)
assert [q for q in qrels if all(r[q][2] is not None
                                for r in scores.values())] == ["q1"]
```

The assertions check duplicate handling, rank sensitivity, undefined gain, and distinct treatment of missing, failed, unjudged and successful empty observations. Only q1 is available in both runs for the comparison. The synthetic numbers illustrate the formulas; they are not performance claims.

## Report coverage, not just an average

An empty successful search is evidence about retrieval. A timeout is evidence about availability. A missing observation may indicate a collection problem. An unjudged result indicates incomplete labeling. Preserve all those counts, and compute comparisons on the same query IDs for which the metric is available across all runs. Report how many queries are included. Fair relevance comparisons on the common subset can still be biased when missing outcomes are non-random, so keep availability separately visible.

For a real evaluation, increase the size and diversity of a predeclared query set, pool judgments, repeat on different dates, and make the evaluation process reproducible. Precision and nDCG alone do not measure trustworthiness, latency, or exhaustive recall. A small relevance exercise can improve an application, but it does not establish a universal ranking of search engines.
