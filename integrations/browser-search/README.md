# Purili Search browser provider

This standalone manifest-only extension adds Purili to the browser's search provider list. It does not change the default search engine, homepage, startup page, or new tab page. No content scripts, background scripts, host permissions, storage, analytics, redirects, suggestions or third-party requests are needed. When users explicitly select Purili for a search, their search terms are sent to https://puri.li/search?q=… directly by the browser. Privacy policy: https://puri.li/privacy.

## Local testing

Firefox 140+: open `about:debugging#/runtime/this-firefox`, choose Load Temporary Add-on and select `firefox/manifest.json`. Open Settings → Search, verify Purili appears without changing the existing default, then select Purili for a test search and check the URL. No permanent signature is included in this package; AMO signs it on publication.

Chrome Windows/macOS: enable Developer mode at `chrome://extensions`, Load unpacked → `chrome/`. Open Settings → Search engine → Manage search engines and site search; verify Purili is present without changing the existing default. Type `purili` then Tab and search. Native settings overrides are not supported on Linux according to Chrome's API documentation; use the existing Purili OpenSearch XML or manual search engine setup on those platforms.

## Publishing

Firefox: sign in at https://addons.mozilla.org/developers/, submit `dist/purili-firefox.zip` as a listed extension. Use listing name Purili Search; category Search Tools; homepage https://puri.li/; privacy policy https://puri.li/privacy; store text: “Adds Purili as an optional search engine without changing your current default. Your queries are sent directly to Purili only when you choose Purili. No analytics, scripts or additional permissions.” The built-in Firefox consent declares search-term transmission; min version 140 avoids older consent UI requirements.

Chrome: sign in at https://chrome.google.com/webstore/devconsole/ and verify ownership of puri.li in Google Search Console on the same developer account before publishing `dist/purili-chrome.zip`. Any developer registration/fee, domain proof or store terms acceptance must be handled transparently by the publisher. Use the same listing disclosure and select appropriate data-use classifications for search terms. Confirm Windows/macOS behavior before submission. 

No submission, signing, or remote publishing has been done. For a no-extension alternative users can already add Purili using https://puri.li/opensearch.xml or the documented manual engine URL at https://puri.li/why.
