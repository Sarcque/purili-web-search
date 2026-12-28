# External web search for a personal website

Add a small opt-in search form to a personal blog or noncommercial website. No API key, JavaScript or backend is needed. The form navigates to Purili's hosted search page only when the visitor submits it.

Open [index.html](index.html) or copy its form into your site. Keep the label, external-destination disclosure and linked help text. The standalone page sets a no-referrer policy; review your own page's policy when embedding. The template has no resources loaded from Purili, analytics, autocomplete or query logging. The submitted query is sent to Purili and appears in the destination URL/browser history; do not enter sensitive information.

## Is this local site search?

No. This uses the public web index, and coverage of your pages is not guaranteed. The official [search documentation](https://puri.li/developer/documentation) describes the `site:example.org` operator; visitors may try adding it to a query manually. Do not rely on it to enforce scope, or use this as a private-site index. For a static website requiring complete, local-only search, consider [Pagefind](https://pagefind.app/) instead.

## Verification

Checked 28 December 2026:
- The hosted search URL returned 200 HTML with the original query `site:python.org python tutorial` in its search input.
- The hosted search URL also returned 200 and preserved the punctuation in `C++ & Rust` after standard form encoding.
- The API returned 200 and 10 results for an ordinary public-web query (`independent search engine`).
- Domain-scoped API queries for europa.eu, python.org and wikipedia.org all returned HTTP 503. Scope/results could not be verified and no domain-scoped feature is promised here.

Run the structural and query-encoding fixture tests with `python3 test_form.py`. These tests check the form contract, not live browser rendering.

Use only for personal, noncommercial public-web searches, as required by Purili's current [terms](https://puri.li/terms); review its [privacy policy](https://puri.li/privacy). The service has no availability guarantee.
