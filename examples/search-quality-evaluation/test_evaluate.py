import unittest
import json
import math
from pathlib import Path
from evaluate import evaluate

class Tests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path(__file__).with_name("synthetic.json").read_text())

    def test_duplicates_and_rank(self):
        report = evaluate(self.data, 3)
        alpha = report["runs"]["fictional-alpha"]["queries"]["q1"]
        self.assertAlmostEqual(alpha["precision"], 2 / 3)
        self.assertAlmostEqual(alpha["ndcg"], (3 + 7 / math.log2(3)) / (7 + 3 / math.log2(3) + 1 / 2))
        self.assertEqual(report["runs"]["fictional-beta"]["queries"]["q1"]["ndcg"], 1)

    def test_distinguish_empty_missing_failure_unjudged(self):
        runs = evaluate(self.data, 3)["runs"]
        a, b = runs["fictional-alpha"]["queries"], runs["fictional-beta"]["queries"]
        self.assertEqual(a["q2"]["status"], "failed")
        self.assertEqual(b["q3"]["status"], "missing")
        self.assertEqual(a["q3"]["precision"], 0)
        self.assertEqual(a["q3"]["ndcg"], 0)
        self.assertEqual(a["q4"]["status"], "unjudged")
        self.assertIsNone(a["q4"]["precision"])
        self.assertIsNone(a["q5"]["ndcg"]) # no positive gain in judged pool

    def test_same_query_cohorts(self):
        report = evaluate(self.data, 3)
        self.assertEqual(report["common_query_ids"]["precision"], ["q1", "q5"])
        self.assertEqual(report["common_query_ids"]["ndcg"], ["q1"])
        self.assertAlmostEqual(report["runs"]["fictional-alpha"]["precision"]["common_mean"], 1 / 3)

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            evaluate(self.data, 0)
        self.data["judgments"]["q1"]["a"] = True
        with self.assertRaises(ValueError):
            evaluate(self.data, 3)

if __name__ == "__main__":
    unittest.main()
