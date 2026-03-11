"""HTTP request tool for miniClaw."""

import json
from typing import Optional, Union, Dict, Any
import requests
from langchain_core.tools import BaseTool
from pydantic import Field


class HttpTool(BaseTool):
    """Tool for making HTTP requests."""

    name: str = "http_request"
    description: str = """Make HTTP requests to APIs. Input should be a JSON string with:
    - url: The URL to request
    - method: HTTP method (GET, POST, PUT, DELETE)
    - headers: Optional headers as JSON string
    - body: Optional request body as JSON string

    Example: {"url": "https://api.example.com/data", "method": "GET", "headers": {"Authorization": "Bearer token"}}
    Returns the response status, headers, and body."""

    timeout: int = Field(default=30)

    def _run(self, request_json: str) -> str:
        """Make an HTTP request."""
        try:
            # Parse the JSON input
            request_data = json.loads(request_json)

            url = request_data.get("url")
            if not url:
                return "Error: No URL provided in request"

            method = request_data.get("method", "GET").upper()
            headers = request_data.get("headers", {})
            body = request_data.get("body")

            # Validate method
            if method not in ["GET", "POST", "PUT", "DELETE", "PATCH"]:
                return f"Error: Invalid HTTP method '{method}'"

            # Make the request
            response = requests.request(
                method=method,
                url=url,
                headers=headers,
                json=body if body and method in ["POST", "PUT", "PATCH"] else None,
                timeout=self.timeout
            )

            # Format response
            result = []
            result.append(f"Status: {response.status_code} {response.reason}")
            result.append(f"Headers: {json.dumps(dict(response.headers), indent=2)}")

            # Try to parse response body
            try:
                body_json = response.json()
                result.append(f"Body:\n{json.dumps(body_json, indent=2)}")
            except json.JSONDecodeError:
                result.append(f"Body:\n{response.text[:2000]}")

            return "\n\n".join(result)

        except json.JSONDecodeError as e:
            return f"Error: Invalid JSON format: {str(e)}"
        except requests.RequestException as e:
            return f"Error making HTTP request: {str(e)}"
        except Exception as e:
            return f"Error: {str(e)}"


class JsonGetTool(BaseTool):
    """Tool for simple JSON GET requests."""

    name: str = "json_get"
    description: str = """Make a simple GET request to a JSON API.
    Input should be a URL. Returns the JSON response formatted."""

    def _run(self, url: str) -> str:
        """Make a simple GET request."""
        if not url:
            return "Error: No URL provided"

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            return json.dumps(response.json(), indent=2)

        except requests.RequestException as e:
            return f"Error: {str(e)}"
        except json.JSONDecodeError:
            return f"Response is not valid JSON: {response.text[:500]}"
        except Exception as e:
            return f"Error: {str(e)}"


def get_http_tools() -> list[BaseTool]:
    """Get instances of HTTP tools."""
    return [HttpTool(), JsonGetTool()]
