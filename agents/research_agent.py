"""
Research Agent - Factual question answering agent.

This agent specializes in gathering background context and
answering factual questions about a research topic.
"""

from .base import call_llm, format_topic_log, log_agent_response


def run(topic: str, research_brief: str, run_id: str = "") -> str:
    """
    Research a strategic question on the topic.

    Args:
        topic: The research topic
        research_brief: The strategic question or brief to research
        run_id: Collaboration run identifier for log inspection

    Returns:
        The research agent's factual response
    """
    shared_context = format_topic_log(topic, limit=6)
    prompt = f"""You are the Research Agent for AthenaCore, a collaborative strategy team.

Topic: {topic}
Research brief: {research_brief}

Shared topic memory:
{shared_context or "No prior memory yet."}

Provide a grounded research pass that helps the rest of the team reason well.

Write four short sections:
1. Core Question
2. Relevant Findings
3. Architecture or Operating Levers
4. Open Questions

Stay factual, specific, and concise."""
    answer = call_llm(prompt)
    log_agent_response(
        topic,
        "Research Agent",
        answer,
        {"kind": "analysis", "run_id": run_id},
    )
    return answer
