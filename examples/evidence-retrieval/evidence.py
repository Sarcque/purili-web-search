"""Retrieve a small, citation-ready evidence bundle from Purili."""
import argparse
import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

BASE = "https://puri.li"
MAX_RESPONSE = 2_000_000


def api(path, payload):
    req = Request(
        BASE + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "Accept": "application/json"},
    )
    with urlopen(req, timeout=10) as response:
        raw = response.read(MAX_RESPONSE + 1)
    if len(raw) > MAX_RESPONSE:
        raise ValueError("Response exceeds size limit")
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Unexpected response shape")
    return data


def clip(text, limit):
    return text[:limit] if isinstance(text, str) else ""


def retrieve(query, fetch=api):
    search = fetch("/api/search", {"q": query, "page": 1, "exact": True})
    results = search.get("results")
    if not isinstance(results, list):
        raise ValueError("Search response has no results array")

    evidence = []
    seen = set()
    for hit in results:
        if len(evidence) == 2:
            break
        if not isinstance(hit, dict):
            continue
        url = hit.get("url")
        if not isinstance(url, str):
            continue
        try:
            parsed = urlsplit(url)
        except ValueError:
            continue
        if parsed.scheme not in ("http", "https") or not parsed.hostname or url in seen:
            continue
        seen.add(url)
        row = {
            "id": f"S{len(evidence) + 1}",
            "url": url,
            "title": clip(hit.get("title"), 250),
            "search_source": hit.get("source"),
            "coverage": "search-result-only",
            "text": clip(hit.get("description"), 800),
        }
        try:
            page = fetch("/api/context", {"url": url})
        except HTTPError as exc:
            if exc.code != 404:
                raise
            # A result can be searchable without stored page context.
        else:
            passages = page.get("passages")
            if isinstance(passages, list):
                text = "\n".join(p for p in passages[:3] if isinstance(p, str))
            else:
                text = ""
            text = text or clip(page.get("content"), 1800) or clip(page.get("summary"), 1800)
            if text:
                row.update(
                    text=clip(text, 1800),
                    coverage=page.get("coverage", "unknown"),
                    context_source=page.get("source"),
                    live_fetch=page.get("liveFetch"),
                )
        evidence.append(row)
    return {"query": query, "sources": evidence}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    args = parser.parse_args()
    try:
        bundle = retrieve(args.query)
    except (HTTPError, URLError, TimeoutError, ValueError) as exc:
        parser.exit(1, f"Retrieval failed: {exc}\n")
    print(json.dumps(bundle, indent=2, ensure_ascii=False))
