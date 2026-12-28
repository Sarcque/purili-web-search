"""Offline fixture checks; no network requests."""
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlencode, urlsplit, parse_qs

class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.feed(Path(__file__).with_name("index.html").read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

class FormTest(unittest.TestCase):
    def setUp(self):
        self.tags = Document().tags
        self.form, = [a for t, a in self.tags if t == "form"]
        self.input, = [a for t, a in self.tags if t == "input"]

    def test_submit_destination(self):
        self.assertEqual(self.form["method"], "get")
        self.assertEqual(self.form["action"], "https://puri.li/search")
        self.assertEqual(self.input["name"], "q")
        self.assertIn("required", self.input)

    def test_no_external_resources_or_scripts(self):
        self.assertFalse(any(t in {"script", "iframe", "img", "link", "object", "embed", "audio", "video"} for t, _ in self.tags))
        self.assertFalse(any("src" in a or "href" in a for _, a in self.tags))

    def test_accessibility(self):
        self.assertTrue(any(t == "label" and a.get("for") == self.input["id"] for t, a in self.tags))
        self.assertTrue(any(a.get("id") == self.input["aria-describedby"] for _, a in self.tags))
        self.assertTrue(any(t == "button" and a.get("type") == "submit" for t, a in self.tags))

    def test_form_encoding(self):
        for query in ("C++ & Rust", "café / Thé", "site:example.org notes", "x=y#z?"):
            with self.subTest(query=query):
                url = self.form["action"] + "?" + urlencode({self.input["name"]: query})
                parts = urlsplit(url)
                self.assertEqual(parts.hostname, "puri.li")
                self.assertEqual(parts.path, "/search")
                self.assertEqual(parse_qs(parts.query), {"q": [query]})
                self.assertEqual(parts.fragment, "")

if __name__ == "__main__":
    unittest.main()
