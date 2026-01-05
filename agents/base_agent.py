from typing import Any, Dict, Optional
from abc import ABC, abstractmethod

from llm.provider import get_llm
from tools.registry import ToolRegistry, Tool
from tools.communication.approval_guard import ApprovalRequired


class BaseAgent(ABC):
    """
    Base class for all agents in AgenticAIPlatform6.

    Agents:
    - reason using LLMs
    - request tools via ToolRegistry
    - never access infrastructure directly
    """

    def __init__(
        self,
        name: str,
        role: str,
        tool_registry: ToolRegistry,
        llm_role: Optional[str] = None,
    ):
        self.name = name
        self.role = role
        self.tool_registry = tool_registry
        self.llm_role = llm_role or role

        self.llm = get_llm(self.llm_role)

    # -------------------
    # Core Reasoning API
    # -------------------

    @abstractmethod
    def run(self, input_data: Any) -> Any:
        """
        Main entry point for the agent.
        Must be implemented by subclasses.
        """
        pass

    # -------------------
    # Tool Execution
    # -------------------

    def use_tool(self, tool_name: str, parameters: Dict[str, Any]) -> Any:
        """
        Safely execute a tool via the registry.
        """
        tool: Tool = self.tool_registry.get_tool(
            name=tool_name,
            agent_role=self.role,
        )

        if tool.requires_approval:
            raise ApprovalRequired(
                f"Tool '{tool.name}' requires human approval."
            )

        return tool.function(**parameters)

    # -------------------
    # LLM Access
    # -------------------

    def ask_llm(self, prompt: str, **kwargs) -> str:
        """
        Query the agent's assigned LLM.
        """
        response = self.llm.invoke(prompt, **kwargs)
        return response

    # -------------------
    # Utility
    # -------------------

    def __repr__(self):
        return f"<Agent name={self.name} role={self.role}>"
