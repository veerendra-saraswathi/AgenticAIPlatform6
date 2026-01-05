from tools.registry import Tool, ToolCategory

def browse(url: str) -> dict:
    return {"url": url, "status": "fetched"}

BROWSER_TOOL = Tool(
    name="browser_browse",
    description="Browse a webpage using a headless browser",
    category=ToolCategory.WEB,
    parameters={"url": "string"},
    function=browse,
    allowed_roles=["researcher", "executor"],
)
