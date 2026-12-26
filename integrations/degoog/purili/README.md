# Purili for Degoog

A native web search engine for [Degoog](https://github.com/degoog-org/degoog). It sends search requests through Degoog's configured transport to Purili's public JSON API, with no API key or PHP/4get bridge required.

Add `https://github.com/Sarcque/purili-web-search` as a repository in Degoog's Store settings, install the Purili engine, and enable it in your engine settings. If using the existing 4get Purili scraper, disable one to avoid duplicate requests.

When enabled, queries are sent to Purili. See the [API documentation](https://puri.li/developer/documentation) and Purili's privacy policy on the website. The engine provides web search with pagination; time and regional filters are not supported by this adapter.
