from agents.base_agent import BaseAgent

class ResearchAgent(BaseAgent):
    def run(self, query: str):
        search_results = self.use_tool(
            "web_search",
            {"query": query}
        )
        summary = self.ask_llm(
            f"Summarize these results:\n{search_results}"
        )
        return summary
