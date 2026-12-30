"""Offline ranking evaluation for manually collected and judged search results."""
import argparse
import json
import math
from collections import Counter
from pathlib import Path
from statistics import mean


def dcg(grades):
    return sum((2 ** g - 1) / math.log2(rank + 2)
               for rank, g in enumerate(grades))


def evaluate(data, k):
    if type(k) is not int or k < 1:
        raise ValueError("k must be a positive integer")
    judgments = data["judgments"]
    runs = data["runs"]
    if not isinstance(judgments, dict) or not judgments or not isinstance(runs, dict) or not runs:
        raise ValueError("judgments and runs must be nonempty objects")
    for labels in judgments.values():
        if not isinstance(labels, dict) or any(type(g) is not int or g not in range(4) for g in labels.values()):
            raise ValueError("judgments must map document IDs to integer grades 0–3")
    result = {}
    for name, run in runs.items():
        if not isinstance(run, dict) or set(run) - set(judgments):
            raise ValueError("run contains unknown query IDs or is not an object")
        rows = {}
        for query, labels in judgments.items():
            entry = run.get(query)
            row = {"status": "missing", "precision": None, "ndcg": None, "unjudged": 0}
            if query not in run:
                rows[query] = row
                continue
            if not isinstance(entry, dict):
                raise ValueError("query entry must be an object")
            status = entry.get("status")
            if status == "failed":
                if entry.get("results"):
                    raise ValueError("failed query cannot contain results")
                row["status"] = "failed"
                rows[query] = row
                continue
            if status != "ok":
                raise ValueError("status must be ok or failed")
            docs = entry.get("results")
            if not isinstance(docs, list) or any(not isinstance(d, str) or not d for d in docs):
                raise ValueError("results must be a list of nonempty document IDs")
            top = docs[:k]
            row["unjudged"] = len(set(top) - set(labels))
            if row["unjudged"]:
                row["status"] = "unjudged"
            else:
                seen = set()
                grades = []
                for doc in top:
                    grades.append(0 if doc in seen else labels[doc])
                    seen.add(doc)
                ideal = dcg(sorted(labels.values(), reverse=True)[:k])
                row.update(status="ok", precision=sum(g >= 2 for g in grades) / k,
                           ndcg=dcg(grades) / ideal if ideal > 0 else None)
            rows[query] = row
        result[name] = {"queries": rows, "status_counts": dict(Counter(r["status"] for r in rows.values()))}

    # Keep same-query comparisons available without dropping failures from counts.
    cohorts = {}
    for metric in ("precision", "ndcg"):
        paired = [q for q in judgments if all(run["queries"][q][metric] is not None
                                               for run in result.values())]
        cohorts[metric] = paired
        for run in result.values():
            values = [r[metric] for r in run["queries"].values() if r[metric] is not None]
            run[metric] = {"scored": len(values), "mean": mean(values) if values else None,
                           "common_mean": mean(run["queries"][q][metric] for q in paired) if paired else None}
    return {"k": k, "query_count": len(judgments), "common_query_ids": cohorts, "runs": result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    parser.add_argument("-k", type=int, default=5)
    args = parser.parse_args()
    try:
        data = json.loads(args.fixture.read_text(encoding="utf-8"))
        print(json.dumps(evaluate(data, args.k), indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
