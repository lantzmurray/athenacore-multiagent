"""
Orchestrator - Coordinates all AthenaCore agents.

This module provides a unified interface to run any agent
and orchestrate team-based research workflows.
"""

from agents import (
    research_agent,
    summarizer_agent,
    devil_agent,
    insight_agent
)


def run_agent(agent: str, topic: str, query: str = ""):
    """
    Run a specific agent on the given topic.

    Args:
        agent: Agent name (Research, Summarizer, Devil, Insight)
        topic: The research topic
        query: Optional query for the Research Agent

    Returns:
        The agent's response
    """
    if agent == "Research":
        return research_agent.run(topic, query)
    elif agent == "Summarizer":
        return summarizer_agent.run(topic)
    elif agent == "Devil":
        return devil_agent.run(topic)
    elif agent == "Insight":
        return insight_agent.run(topic)
    return "Unknown agent."