# Purili Search browser provider

This standalone manifest-only extension adds Purili to the browser's search provider list. It does not change the default search engine, homepage, startup page, or new tab page. No content scripts, background scripts, host permissions, storage, analytics, redirects, suggestions or third-party requests are needed. When users explicitly select Purili for a search, their search terms are sent to https://puri.li/search?q=… directly by the browser. Privacy policy: https://puri.li/privacy.

## Install

Firefox 140+: [Purili Search on Mozilla Add-ons](https://addons.mozilla.org/en-US/firefox/addon/purili-search/). Mozilla’s [public Add-ons API](https://addons.mozilla.org/api/v5/addons/addon/purili-search/) reports version 1.0.0 as public (checked 30 December 2026). Installation is optional and the existing search default is preserved by the manifest.

OpenSearch: [Purili in the Mycroft Project catalogue](https://mycroftproject.com/search-engines.php?name=puri.li) (listed 30 December 2026). The search destination and descriptor were checked; Mycroft marks the plugin Untested, and a complete browser installation has not been verified.

Chrome: not published in the Chrome Web Store. Use manual search-engine setup or local testing where supported.

## Local testing

Firefox 140+: open `about:debugging#/runtime/this-firefox`, choose Load Temporary Add-on and select `firefox/manifest.json`. Open Settings → Search, verify Purili appears without changing the existing default, then select Purili for a test search and check the URL. This is a temporary installation of the local source, not the signed Mozilla Add-ons distribution.

Chrome Windows/macOS: enable Developer mode at `chrome://extensions`, Load unpacked → `chrome/`. Open Settings → Search engine → Manage search engines and site search; verify Purili is present without changing the existing default. Type `purili` then Tab and search. Native settings overrides are not supported on Linux according to Chrome's API documentation; use the existing Purili OpenSearch XML or manual search engine setup on those platforms.

## Publishing

Firefox: version 1.0.0 is listed on Mozilla Add-ons. The source manifest declares transmission of search terms and requires Firefox 140 or newer. Future updates should use the existing listing.

Chrome: sign in at https://chrome.google.com/webstore/devconsole/ and verify ownership of puri.li in Google Search Console on the same developer account before publishing `dist/purili-chrome.zip`. Any developer registration/fee, domain proof or store terms acceptance must be handled transparently by the publisher. Disclose that search queries are sent directly to Purili when selected, and select appropriate data-use classifications. Confirm Windows/macOS behavior before submission.

The Chrome package remains local/unlisted. For a no-extension alternative users can add Purili using https://puri.li/opensearch.xml or the documented manual engine URL at https://puri.li/why.
