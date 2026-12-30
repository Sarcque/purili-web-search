# Human-labelled search quality evaluation

A small, offline Python example for assessing ranked web results from any engine. No packages, network requests or automatic search collection.

```sh
python3 evaluate.py synthetic.json -k 3
python3 -m unittest test_evaluate.py
```

All fixture rankings and grades are invented. The output is a worked metric example, **not an evaluation of Purili or any real search engine**.

The separate [human-written multilingual query examples](QUERY_EXAMPLES.md) are starting points for designing a manual test; no rankings or scores are associated with them.

## How to collect a small, fair test

1. Decide and freeze your public, non-sensitive queries and intents before seeing results. Assign opaque IDs (q1, q2, etc.).
2. Collect the first k organic results manually at comparable times and settings. Record the date, locale, query correction, and settings separately. A failed request (including HTTP 503) is a failure, not an empty result. Never bulk collect. Purili's [API documentation](https://puri.li/developer/documentation) describes ranked result URLs. Its [terms](https://puri.li/terms) currently permit only personal, non-commercial use and forbid abusive or bulk extraction. Respect other services' terms as well.
3. Build a pooled set of distinct documents returned by all engines; use shared opaque document IDs for the same document. Document any URL normalization. Randomize candidates for each query, conceal engine identity and rank from human judges, and assess against the fixed intent using a consistent rubric:
   - 0: unrelated or unusable
   - 1: related but does not answer the intent
   - 2: substantially satisfies the intent
   - 3: directly and fully satisfies it
   Do not assume an unseen document is irrelevant. If unsure, leave it unlabeled. Where feasible, ask a second judge to rate independently and resolve disagreements.
4. Save the grades and rank lists in the format of synthetic.json and evaluate. Keep raw queries, sensitive documents, and local identifiers private. Publish only what you have permission to publish.

## Input format

- `judgments`: object keyed by query ID; each value is an object mapping document ID to integer grade 0–3 (empty object allowed).
- `runs`: object keyed by engine label; each value is keyed by query ID and contains either `{"status":"ok","results":["doc1","doc2"]}` in rank order, or `{"status":"failed"}`. An omitted query ID is missing, distinct from failed or an actual empty successful result. All query IDs must be in judgments.
- Use the same frozen query set and pooled judgments for every run. Results after k are ignored.

## Metrics and limitations

- Precision@k counts distinct returned documents graded 2 or 3, divided by k even when fewer results are returned. Repeated document IDs occupy a rank but receive zero credit after the first occurrence.
- nDCG@k uses gain 2^grade − 1 and rank discount log2(rank + 1) (rank starts at 1). The ideal ranking is formed from all judged documents in the pool, not just one engine's returned results. If the pool has no positive gain, nDCG is undefined (null).
- A top-k unjudged document makes both scores unavailable, rather than assigning it zero. Failures and missing observations also receive no scores. A successful empty result has precision zero and nDCG zero if the ideal gain is positive.
- Report failure, missing and unjudged counts alongside the per-run means; do not compare unpaired means from different subsets. Common-query means score the identical set of queries available for each metric in every run. These too may exclude failures, so they do not measure availability.
- This is a small pooled relevance exercise, not exhaustive recall, latency, trustworthiness, index coverage or a representative benchmark. Metric values depend on the chosen queries and judgments.
