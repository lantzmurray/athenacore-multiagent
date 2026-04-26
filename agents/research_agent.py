"""
Research Agent - Factual question answering agent.

This agent specializes in gathering background context and
answering factual questions about a research topic.
"""

from .base import call_llm, log_agent_response


def run(topic: str, query: str):
    """
    Research a specific question on the topic.

    Args:
        topic: The research topic
        query: The factual question to research

    Returns:
        The research agent's factual response
    """
    prompt = f"Research question: {query}\nRespond factually and concisely."
    answer = call_llm(prompt)
    log_agent_response(topic, "Research Agent", answer)
    return answer