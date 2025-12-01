"""Web search tool."""


class WebSearch:
    """Lightweight wrapper for web search (stub)."""

    def __init__(self, api_key: str = None):
        self.api_key = api_key

    def search(self, query: str, num_results: int = 5) -> list:
        """Search the web (placeholder).

        Args:
            query: search string
            num_results: number of results to return

        Returns:
            List of result dicts with 'title', 'url', 'snippet'
        """
        return [
            {"title": f"Result {i+1}", "url": f"https://example.com/{i+1}", "snippet": f"Snippet for {query}"}
            for i in range(num_results)
        ]

    def search_and_extract(self, query: str, extract_summary: bool = True) -> dict:
        """Search and extract info (placeholder)."""
        results = self.search(query)
        return {"query": query, "results": results, "summary": f"Found {len(results)} results for '{query}'"}
