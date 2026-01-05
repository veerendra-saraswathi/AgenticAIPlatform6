"""
LLM provider abstraction for AgenticAIPlatform6.

Responsible for:
- Routing agents to correct LLMs
- Abstracting model selection logic
"""

from langchain_community.llms import Ollama


def get_llm(role: str = "default"):
    """
    Return an LLM instance based on agent role.
    """

    if role in ("planner", "architect"):
        model = "gpt-oss:20b"
        temperature = 0.1
    else:
        model = "mistral:latest"
        temperature = 0.3

    return Ollama(
        model=model,
        temperature=temperature,
    )


