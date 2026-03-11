"""Web search tool for miniClaw."""

import requests
from typing import Optional
from langchain_core.tools import BaseTool
from pydantic import Field
from bs4 import BeautifulSoup


class SearchTool(BaseTool):
    """Tool for searching the web."""

    name: str = "search"
    description: str = """Search the web for information. Input should be a search query.
    Returns search results with titles and snippets."""

    max_results: int = Field(default=5)

    def _run(self, query: str) -> str:
        """Search the web and return results."""
        if not query:
            return "Error: No search query provided"

        try:
            # Using DuckDuckGo HTML (no API key required)
            url = "https://html.duckduckgo.com/html/"
            params = {"q": query}

            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")
            results = []

            # Find search result divs
            for result in soup.select(".result__body")[:self.max_results]:
                title_elem = result.select_one(".result__a")
                snippet_elem = result.select_one(".result__snippet")
                link_elem = result.select_one(".result__url")

                if title_elem:
                    title = title_elem.get_text(strip=True)
                    link = title_elem.get("href", "")
                    snippet = snippet_elem.get_text(strip=True) if snippet_elem else ""
                    results.append(f"Title: {title}\nLink: {link}\nSnippet: {snippet}\n")

            if results:
                return "Search Results:\n" + "\n---\n".join(results)
            else:
                return "No search results found"

        except requests.RequestException as e:
            return f"Error during search: {str(e)}"
        except Exception as e:
            return f"Error: {str(e)}"


class FetchTool(BaseTool):
    """Tool for fetching web page content."""

    name: str = "fetch"
    description: str = """Fetch and extract text content from a URL.
    Input should be a valid URL. Returns the page title and main content."""

    def _run(self, url: str) -> str:
        """Fetch a URL and extract content."""
        if not url:
            return "Error: No URL provided"

        # Basic URL validation
        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()

            # Get title
            title = soup.title.string if soup.title else "No title"

            # Get main content (body text)
            body = soup.body.get_text(separator="\n", strip=True) if soup.body else ""

            # Truncate if too long
            if len(body) > 5000:
                body = body[:5000] + "\n\n... (truncated)"

            return f"Title: {title}\n\nContent:\n{body}"

        except requests.RequestException as e:
            return f"Error fetching URL: {str(e)}"
        except Exception as e:
            return f"Error: {str(e)}"


def get_search_tools() -> list[BaseTool]:
    """Get instances of search tools."""
    return [SearchTool(), FetchTool()]
