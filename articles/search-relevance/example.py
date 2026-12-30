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
