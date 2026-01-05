from tools.registry import Tool, ToolCategory

def git_status() -> str:
    return "clean"

GIT_READ_TOOL = Tool(
    name="git_status",
    description="Read-only git status",
    category=ToolCategory.DEV,
    parameters={},
    function=git_status,
    allowed_roles=["executor"],
)
