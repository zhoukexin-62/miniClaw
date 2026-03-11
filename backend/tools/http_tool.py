import httpx
from bs4 import BeautifulSoup
from langchain_core.tools import tool


@tool
def fetch(url: str) -> str:
    """Fetch the content of a web page and return the text content. Provide the full URL."""
    try:
        with httpx.Client(timeout=15, follow_redirects=True) as client:
            response = client.get(url, headers={"User-Agent": "miniClaw/1.0"})
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            for tag in soup(["script", "style", "nav", "footer", "header"]):
                tag.decompose()
            text = soup.get_text(separator="\n", strip=True)
            lines = [line for line in text.splitlines() if line.strip()]
            return "\n".join(lines[:200])
    except httpx.HTTPStatusError as e:
        return f"HTTP error {e.response.status_code}: {str(e)}"
    except Exception as e:
        return f"Error fetching URL: {str(e)}"


@tool
def http_request(method: str, url: str, headers: dict = None, body: str = None) -> str:
    """Send an HTTP request and return the response. Supported methods: GET, POST, PUT, DELETE, PATCH."""
    try:
        with httpx.Client(timeout=15, follow_redirects=True) as client:
            req_headers = headers or {}
            response = client.request(
                method=method.upper(),
                url=url,
                headers=req_headers,
                content=body.encode() if body else None,
            )
            return f"Status: {response.status_code}\nBody:\n{response.text[:2000]}"
    except Exception as e:
        return f"Error making HTTP request: {str(e)}"


fetch_tool = fetch
http_request_tool = http_request
