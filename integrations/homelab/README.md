# Use Purili with self-hosted home dashboards

Homepage, Homarr and Dashy already support custom search URLs. Personal, non-commercial home users can opt in to Purili without installing a plugin, using an API key, or modifying upstream code.

## Homepage

Add this search widget to your existing `widgets.yaml`:

```yaml
- search:
    provider: custom
    url: https://puri.li/search?q=
    target: _blank
    showSearchSuggestions: false
```

See the [Homepage custom search widget documentation](https://gethomepage.dev/widgets/info/search/). Keep any existing widgets intact. To revert, restore your previous widget configuration. This recipe leaves suggestions off; the query is sent to Purili when you submit it.

## Homarr

In Homarr's search engine management page, choose to create a custom engine and set:

| Field | Value |
|---|---|
| Name | Purili |
| Short | p (or an unused shortcut) |
| Search template | `https://puri.li/search?q=%s` |

Save the custom engine; open Spotlight and select Purili for a public web search. The [Homarr search engine documentation](https://homarr.dev/docs/management/search-engines/) explains the engine management page and how shortcuts work. Remove the custom engine to revert.

## Dashy

Add an unused bang to your current dashboard configuration. This preserves your existing default search engine; only searches explicitly using `/purili` are sent to Purili.

```yaml
appConfig:
  webSearch:
    searchBangs:
      /purili: 'https://puri.li/search?q='
```

Merge the entry into your existing `searchBangs` mapping rather than replacing it. Type `/purili C++ & Rust` into Dashy's search bar and press Enter. Dashy removes the bang, URL-encodes the query and uses your existing web-search opening method. Web search must be enabled.

If you prefer Purili for all submitted web searches from your own dashboard, you can instead set `appConfig.webSearch.searchEngine: custom` and `appConfig.webSearch.customSearchEngine: 'https://puri.li/search?q='`. Remove the custom bang or restore the previous search-engine settings to revert.

See [Dashy's web search and custom bangs documentation](https://docs.dashy.to/docs/searching/#using-bangs). On 31 December 2026, nine offline dispatch cases passed against the actual search helpers and submission method in [Dashy 4.10.17 source](https://github.com/Lissy93/dashy/tree/0894141bf8b63f5274f23244ba24cd7c072716cb), with navigation mocked: explicit bang, ordinary default search, other built-in bang, custom engine, Unicode and punctuation, blank input and disabled web search. The full Dashy UI was not run.

## StartOS / SearXNG

The [Start9 SearXNG 2026.12.1:0 release notes](https://github.com/Start9Labs/searxng-startos/releases/tag/v2026.12.1_0) list Purili among newly included engines, disabled by default. The [upstream SearXNG settings](https://github.com/searxng/searxng/blob/master/searx/settings.yml) also mark Purili web search inactive and disabled (checked 30 December 2026). This is a downstream inclusion, not a separately maintained Purili app or evidence of active use. The [wrapper documentation](https://github.com/Start9Labs/searxng-startos#engine-api-keys-set-engine-keys) describes engine overrides for paid API-key providers; no keyless activation recipe has been verified for Purili in StartOS.

## Verification and limitations

Checked 27 December 2026 against the linked upstream documentation. The search destination returned HTTP 200 HTML for two URL-encoded examples: [site:mozilla.org firefox](https://puri.li/search?q=site%3Amozilla.org%20firefox) and [C++ & Rust](https://puri.li/search?q=C%2B%2B%20%26%20Rust). URL decoding restored both original strings. This checks the external destination, not the complete dashboard UI; neither full app was run for this recipe.

Use these recipes only for public web searches, not sensitive private queries or internal hostnames. A self-hosted dashboard does not make an external search local: submitting a query opens Purili, subject to its [privacy policy](https://puri.li/privacy) and [terms](https://puri.li/terms). Current terms limit use to personal, non-commercial purposes. There is no uptime guarantee.
