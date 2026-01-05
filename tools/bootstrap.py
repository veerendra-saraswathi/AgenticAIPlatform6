"""
Tool bootstrapper for AgenticAIPlatform6.

Responsibilities:
- Instantiate ToolRegistry
- Import tool modules (which define Tool objects)
- Register tools in a single, centralized place
"""

from tools.registry import ToolRegistry, Tool, ToolCategory

# --- Import tool implementations ---
# NOTE: These imports are intentional side-effects
# Each module exposes TOOL objects that we register explicitly

from tools.web.browser_tool import BROWSER_TOOL
from tools.files.file_manager import FILE_MANAGER_TOOL
from tools.database.base_db_client import DB_READ_TOOL
from tools.api.rest_client import REST_API_TOOL
from tools.dev.git_readonly import GIT_READ_TOOL
from tools.communication.approval_guard import APPROVAL_GUARD_TOOL


def bootstrap_tools() -> ToolRegistry:
    """
    Initialize and return the ToolRegistry with all tools registered.
    """
    registry = ToolRegistry()

    tools = [
        BROWSER_TOOL,
        FILE_MANAGER_TOOL,
        DB_READ_TOOL,
        REST_API_TOOL,
        GIT_READ_TOOL,
        APPROVAL_GUARD_TOOL,
    ]

    for tool in tools:
        registry.register(tool)

    return registry
