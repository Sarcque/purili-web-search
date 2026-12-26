import unittest
from urllib.error import HTTPError
from evidence import retrieve


class EvidenceTests(unittest.TestCase):
    def test_limit_provenance_and_missing_context(self):
        calls = []

        def fetch(path, payload):
            calls.append((path, payload))
            if path == "/api/search":
                return {"results": [
                    {"url": "javascript:alert(1)"},
                    {"url": "https://example.org/a", "title": "A", "source": "crawled"},
                    {"url": "https://example.org/a", "title": "Duplicate"},
                    {"url": "https://example.org/b", "title": "B", "description": "Snippet"},
                    {"url": "https://example.org/c"},
                ]}
            if payload["url"].endswith("/a"):
                return {"passages": ["a" * 3000], "coverage": "stored-extracted-passages",
                        "source": "purili-index", "liveFetch": False}
            raise HTTPError(payload["url"], 404, "Not Found", {}, None)

        result = retrieve("test", fetch)["sources"]
        self.assertEqual(len(result), 2)
        self.assertEqual(len(calls), 3)
        self.assertEqual(result[0]["id"], "S1")
        self.assertEqual(len(result[0]["text"]), 1800)
        self.assertEqual(result[0]["coverage"], "stored-extracted-passages")
        self.assertFalse(result[0]["live_fetch"])
        self.assertEqual(result[1]["coverage"], "search-result-only")
        self.assertEqual(result[1]["text"], "Snippet")

    def test_service_unavailable_does_not_retry(self):
        calls = []

        def fetch(path, payload):
            calls.append(path)
            raise HTTPError(path, 503, "Service Unavailable", {}, None)

        with self.assertRaises(HTTPError):
            retrieve("test", fetch)
        self.assertEqual(calls, ["/api/search"])


if __name__ == "__main__":
    unittest.main()
