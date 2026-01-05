"""
Approval guard utilities for AgenticAIPlatform6.

This module defines:
- ApprovalRequired exception
- Approval request tool (stub)
"""

from tools.registry import Tool, ToolCategory


class ApprovalRequired(Exception):
    """
    Raised when a tool requires human approval
    before execution can proceed.
    """
    pass


def approval_required(message: str) -> str:
    """
    Stub for requesting human approval.
    In production, this could notify Slack, email, etc.
    """
    return f"Approval requested: {message}"


APPROVAL_GUARD_TOOL = Tool(
    name="request_approval",
    description="Request human approval for sensitive actions",
    category=ToolCategory.COMMUNICATION,
    parameters={"message": "string"},
    function=approval_required,
    requires_approval=True,
    allowed_roles=["executor", "planner"],
)
