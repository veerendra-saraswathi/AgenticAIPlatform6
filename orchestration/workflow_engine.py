from typing import TypedDict, List, Dict, Any, Annotated
import operator

from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage

from tools.bootstrap import bootstrap_tools
from agents.base_agent import BaseAgent


# -------------------------------------------------
# 1. Shared Tool Registry (ONE per process)
# -------------------------------------------------

tool_registry = bootstrap_tools()


# -------------------------------------------------
# 2. Workflow State Definition
# -------------------------------------------------

class AgentState(TypedDict):
    messages: Annotated[List[HumanMessage], operator.add]
    task: str
    plan: List[str]
    results: Dict[str, Any]


# -------------------------------------------------
# 3. Concrete Agents (Minimal, Purposeful)
# -------------------------------------------------

class PlannerAgent(BaseAgent):
    def run(self, task: str) -> List[str]:
        prompt = f"""
        Break the following task into clear, executable steps.

        Task:
        {task}

        Return steps as a numbered list.
        """
        response = self.ask_llm(prompt)

        # naive parse (good enough for now)
        steps = [
            line.strip()
            for line in response.splitlines()
            if line.strip() and line[0].isdigit()
        ]

        return steps


class ExecutorAgent(BaseAgent):
    def run(self, plan: List[str]) -> Dict[str, Any]:
        results = {}

        for step in plan:
            # very simple heuristic for now
            if "web" in step.lower():
                results[step] = self.use_tool(
                    "browser_browse",
                    {"url": "https://example.com"}
                )
            elif "file" in step.lower():
                results[step] = self.use_tool(
                    "read_file",
                    {"path": "README.md"}
                )
            else:
                results[step] = f"Executed step: {step}"

        return {
            "success": True,
            "outputs": results,
        }


class ReviewerAgent(BaseAgent):
    def run(self, results: Dict[str, Any]) -> Dict[str, Any]:
        success = results.get("success", False)

        return {
            "success": success,
            "review": "Looks good" if success else "Needs retry",
        }


# -------------------------------------------------
# 4. LangGraph Nodes (Thin Wrappers)
# -------------------------------------------------

def planner_node(state: AgentState) -> Dict[str, Any]:
    agent = PlannerAgent(
        name="planner",
        role="planner",
        tool_registry=tool_registry,
        llm_role="planner",
    )

    plan = agent.run(state["task"])

    return {
        "plan": plan,
        "messages": [
            HumanMessage(content=f"Plan created: {plan}")
        ],
    }


def executor_node(state: AgentState) -> Dict[str, Any]:
    agent = ExecutorAgent(
        name="executor",
        role="executor",
        tool_registry=tool_registry,
        llm_role="default",
    )

    results = agent.run(state["plan"])

    return {
        "results": results,
        "messages": [
            HumanMessage(content=f"Execution results: {results}")
        ],
    }


def reviewer_node(state: AgentState) -> Dict[str, Any]:
    agent = ReviewerAgent(
        name="reviewer",
        role="reviewer",
        tool_registry=tool_registry,
        llm_role="default",
    )

    review = agent.run(state["results"])

    return {
        "results": {
            **state["results"],
            **review,
        },
        "messages": [
            HumanMessage(content=f"Review: {review}")
        ],
    }


# -------------------------------------------------
# 5. Graph Assembly
# -------------------------------------------------

workflow = StateGraph(AgentState)

workflow.add_node("planner", planner_node)
workflow.add_node("executor", executor_node)
workflow.add_node("reviewer", reviewer_node)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "executor")
workflow.add_edge("executor", "reviewer")

workflow.add_conditional_edges(
    "reviewer",
    lambda state: "complete"
    if state["results"].get("success")
    else "retry",
    {
        "complete": END,
        "retry": "executor",
    },
)

agentic_app = workflow.compile()
