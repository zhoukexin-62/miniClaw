from langchain_core.tools import tool

try:
    from duckduckgo_search import DDGS
    _ddgs_available = True
except ImportError:
    _ddgs_available = False


@tool
def search(query: str) -> str:
    """Search the web for information using DuckDuckGo. Returns a list of relevant results with titles, URLs and snippets."""
    if not _ddgs_available:
        return "Error: duckduckgo-search package is not installed."
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=5))
        if not results:
            return "No results found."
        output = []
        for i, r in enumerate(results, 1):
            output.append(f"{i}. {r.get('title', '')}")
            output.append(f"   URL: {r.get('href', '')}")
            output.append(f"   {r.get('body', '')}")
            output.append("")
        return "\n".join(output)
    except Exception as e:
        return f"Error performing search: {str(e)}"


search_tool = search
