from tools.registry import Tool, ToolCategory

def call_api(url: str, method: str = "GET") -> dict:
    return {"url": url, "method": method}

REST_API_TOOL = Tool(
    name="rest_api_call",
    description="Call an external REST API",
    category=ToolCategory.API,
    parameters={"url": "string", "method": "string"},
    function=call_api,
    allowed_roles=["executor"],
)
