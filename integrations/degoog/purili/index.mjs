export const type = "web";

export default class PuriliEngine {
  name = "Purili";
  bangShortcut = "purili";
  isClientExposed = false;

  async executeSearch(query, page = 1, _timeFilter, context) {
    const url = new URL("https://puri.li/api/search");
    url.searchParams.set("q", query);
    url.searchParams.set("page", String(page));
    const response = await (context?.fetch ?? fetch)(url.toString(), {
      headers: { Accept: "application/json" },
    });
    context?.sentinel?.(response, this.name);
    if (!response.ok) throw new Error(`Purili returned HTTP ${response.status}`);
    const data = await response.json();
    if (!Array.isArray(data?.results)) throw new Error("Invalid Purili response");
    if (Number.isFinite(data.totalPages)) context?.pagination?.({ total: data.totalPages });
    return data.results.flatMap((result) => {
      if (typeof result?.title !== "string" || typeof result.url !== "string") return [];
      try {
        const parsed = new URL(result.url);
        if (!["http:", "https:"].includes(parsed.protocol)) return [];
      } catch {
        return [];
      }
      return [{ title: result.title, url: result.url, snippet: typeof result.description === "string" ? result.description : "", source: this.name }];
    });
  }
}
