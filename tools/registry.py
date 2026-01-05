from typing import Callable, Dict, Any, List
from pydantic import BaseModel
from enum import Enum


class ToolCategory(str, Enum):
    CODE = "code"
    WEB = "web"
    FILES = "files"
    DATABASE = "database"
    API = "api"
    COMMUNICATION = "communication"
    DEV = "dev"


class Tool(BaseModel):
    name: str
    description: str
    category: ToolCategory
    parameters: Dict[str, Any]
    function: Callable
    requires_approval: bool = False
    allowed_roles: List[str] = ["executor"]


class ToolRegistry:
    def __init__(self):
        self.tools: Dict[str, Tool] = {}

    def register(self, tool: Tool):
        if tool.name in self.tools:
            raise ValueError(f"Tool already registered: {tool.name}")
        self.tools[tool.name] = tool

    def get_tool(self, name: str, agent_role: str) -> Tool:
        tool = self.tools.get(name)
        if not tool:
            raise KeyError(f"Tool not found: {name}")

        if agent_role not in tool.allowed_roles:
            raise PermissionError(
                f"Agent role '{agent_role}' not allowed to use tool '{name}'"
            )

        return tool

    def list_tools(self, agent_role: str):
        return [
            {
                "name": t.name,
                "description": t.description,
                "category": t.category,
                "parameters": t.parameters,
                "requires_approval": t.requires_approval,
            }
            for t in self.tools.values()
            if agent_role in t.allowed_roles
        ]
