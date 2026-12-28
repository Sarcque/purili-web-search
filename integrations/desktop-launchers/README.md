# Search Purili from Raycast or Alfred

These are optional, local launcher configurations for personal, non-commercial web searches. They open Purili in your browser and leave your browser's default search engine unchanged. No extension, API key, or account is required by Purili.

## Raycast

1. Download [purili-quicklinks.json](purili-quicklinks.json).
2. Open **Import Quicklinks** in Raycast and select the JSON file.
3. Search for **Search Purili**, type a public web query in the argument field, and open it.

Alternatively use **Create Quicklink**, name it `Search Purili`, and enter:

```text
https://puri.li/search?q={argument name="query"}
```

See the [Raycast Quicklinks manual](https://manual.raycast.com/quicklinks) for the JSON import format and argument syntax. For privacy, leave automatic selected-text arguments disabled and disable link previews if you prefer no preview requests. Delete the Quicklink to remove it.

## Alfred

In **Preferences → Features → Web Search → Add Custom Search**, set:

| Field | Value |
|---|---|
| Search URL | `https://puri.li/search?q={query}` |
| Title | `Search Purili for {query}` |
| Keyword | `purili` (or any unused keyword) |
| Encode spaces as | `%20` |

Use Alfred's Test button, save, then type `purili independent search engines` in Alfred and press Return. Remove the custom search to revert. [Alfred's custom search guide](https://www.alfredapp.com/help/features/web-search/custom-searches/) describes the setup.

## Verification and limits

On 28 December 2026 both URL-encoded examples (`independent search engine`, `café & privacy`) returned HTTP 200 from Purili's search page and preserved the exact decoded query in the HTML search input. The Quicklinks JSON follows Raycast's documented import format; Raycast and Alfred themselves were not executed here. This checks the search destination and configuration, not result relevance.

Queries are sent to Purili when opened; do not use confidential or internal searches. Launcher/browser settings may store history or fetch previews. See Purili's [privacy policy](https://puri.li/privacy) (standard security access logs kept up to seven days) and [terms](https://puri.li/terms) (personal, non-commercial use; no availability guarantee). This is a first-party recipe, not an endorsed Raycast or Alfred extension.
