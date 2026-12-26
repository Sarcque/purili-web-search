import { test } from "node:test";
import assert from "node:assert/strict";
import PuriliEngine from "../integrations/degoog/purili/index.mjs";

const sample = { results: [
  { title: "OpenStreetMap", url: "https://openstreetmap.org/", description: "Maps" },
  { title: "Invalid", url: "javascript:alert(1)" },
  { title: "Incomplete" },
  null,
], totalPages: 12 };

test("maps the API, uses configured transport, reports pages and rejects invalid result URLs", async () => {
  let reported, checked;
  const results = await new PuriliEngine().executeSearch("maps & roads", 2, undefined, {
    fetch: async (url, opts) => {
      const parsed = new URL(url);
      assert.equal(parsed.origin, "https://puri.li");
      assert.equal(parsed.pathname, "/api/search");
      assert.equal(parsed.searchParams.get("q"), "maps & roads");
      assert.equal(parsed.searchParams.get("page"), "2");
      assert.equal(opts.headers.Accept, "application/json");
      return Response.json(sample);
    },
    sentinel: (response, name) => { checked = response.ok && name === "Purili"; },
    pagination: (info) => { reported = info; },
  });
  assert.deepEqual(results, [{ title: "OpenStreetMap", url: "https://openstreetmap.org/", snippet: "Maps", source: "Purili" }]);
  assert.deepEqual(reported, { total: 12 });
  assert.equal(checked, true);
});

test("reports HTTP, sentinel and schema errors", async () => {
  const engine = new PuriliEngine();
  await assert.rejects(engine.executeSearch("maps", 1, undefined, { fetch: async () => new Response(null, { status: 429 }) }), /HTTP 429/);
  await assert.rejects(engine.executeSearch("maps", 1, undefined, { fetch: async () => Response.json({}) }), /Invalid Purili response/);
  await assert.rejects(engine.executeSearch("maps", 1, undefined, { fetch: async () => Response.json(sample), sentinel: () => { throw new Error("Blocked"); } }), /Blocked/);
});
