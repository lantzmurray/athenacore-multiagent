"""
Orchestrator - Coordinates all AthenaCore agents.

This module provides a unified interface to run any agent
and orchestrate team-based research workflows.
"""

from datetime import datetime, timezone
from typing import Any, Dict

from agents import (
    fact_checker_agent,
    research_agent,
    summarizer_agent,
    devil_agent,
    insight_agent,
)
from agents.base import log_agent_response

AGENT_REGISTRY = {
    "Research": research_agent.run,
    "Summarizer": summarizer_agent.run,
    "Devil": devil_agent.run,
    "Insight": insight_agent.run,
    "Fact Checker": fact_checker_agent.run,
}

AGENT_SEQUENCE = (
    ("Research Agent", research_agent.run),
    ("Summarizer Agent", summarizer_agent.run),
    ("Devil's Advocate", devil_agent.run),
    ("Fact Checker Agent", fact_checker_agent.run),
    ("Insight Agent", insight_agent.run),
)


class Orchestrator:
    """Run the AthenaCore collaboration flow in a fixed, inspectable order."""

    def generate_run_id(self) -> str:
        """Create a readable run id for UI messages and topic-log inspection."""
        return datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")

    def run_workflow(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Run the full AthenaCore team against one strategic brief."""
        topic = (inputs.get("topic") or "").strip()
        research_brief = (inputs.get("research_brief") or "").strip()

        if not topic:
            raise ValueError("Add a topic so AthenaCore knows where to store the shared memory.")
        if not research_brief:
            raise ValueError("Add a research brief so the team has a question to solve.")

        run_id = self.generate_run_id()
        results = {}

        log_agent_response(
            topic,
            "Workflow Input",
            "\n".join(
                (
                    f"- Topic: {topic}",
                    f"- Research Brief: {research_brief}",
                )
            ),
            {"kind": "input", "run_id": run_id},
        )
        log_agent_response(
            topic,
            "Orchestrator",
            f"Starting AthenaCore collaboration run {run_id}.",
            {"kind": "status", "run_id": run_id},
        )

        for agent_name, agent_runner in AGENT_SEQUENCE:
            results[agent_name] = agent_runner(topic, research_brief, run_id=run_id)

        log_agent_response(
            topic,
            "Orchestrator",
            f"Completed AthenaCore collaboration run {run_id}.",
            {"kind": "status", "run_id": run_id},
        )

        return {
            "topic": topic,
            "run_id": run_id,
            "results": results,
            "final_output": results["Insight Agent"],
        }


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
    agent_runner = AGENT_REGISTRY.get(agent)
    if not agent_runner:
        return "Unknown agent."
    return agent_runner(topic, query, run_id="")


def run_team_workflow(topic: str, research_brief: str) -> Dict[str, Any]:
    """Convenience wrapper for the full team workflow."""
    orchestrator = Orchestrator()
    return orchestrator.run_workflow(
        {"topic": topic, "research_brief": research_brief}
    )
