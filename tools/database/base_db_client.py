from tools.registry import Tool, ToolCategory

def read_db(query: str) -> dict:
    return {"query": query, "rows": []}

DB_READ_TOOL = Tool(
    name="db_read",
    description="Read-only database query",
    category=ToolCategory.DATABASE,
    parameters={"query": "string"},
    function=read_db,
    allowed_roles=["executor"],
)
