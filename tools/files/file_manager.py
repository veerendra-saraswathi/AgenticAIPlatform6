from tools.registry import Tool, ToolCategory

def read_file(path: str) -> str:
    with open(path, "r") as f:
        return f.read()

FILE_MANAGER_TOOL = Tool(
    name="read_file",
    description="Read a file from the local sandbox",
    category=ToolCategory.FILES,
    parameters={"path": "string"},
    function=read_file,
    allowed_roles=["executor"],
)
