"""
Devil's Advocate Agent - Challenges assumptions and raises counterpoints.

This agent reviews accumulated knowledge and identifies risks,
missing considerations, and counterarguments.
"""

from .base import call_llm, format_topic_log, log_agent_response


def run(topic: str, research_brief: str, run_id: str = "") -> str:
    """
    Generate devil's advocate critique of the topic.

    Args:
        topic: The research topic
        research_brief: The strategic question or brief
        run_id: Collaboration run identifier for log inspection

    Returns:
        A critique raising counterarguments and risks
    """
    memory = format_topic_log(topic, limit=10)
    prompt = (
        f"You are AthenaCore's Devil's Advocate.\n\n"
        f"Topic: {topic}\n"
        f"Research brief: {research_brief}\n\n"
        f"Shared topic memory:\n{memory or 'No collaboration history yet.'}\n\n"
        "Challenge the current direction. Focus on weak assumptions, execution "
        "risks, hidden costs, missing evidence, and second-order effects.\n\n"
        "Use this format:\n"
        "- Assumptions to challenge:\n"
        "- Risks and downside scenarios:\n"
        "- Missing evidence before acting:"
    )
    challenge = call_llm(prompt)
    log_agent_response(
        topic,
        "Devil's Advocate",
        challenge,
        {"kind": "analysis", "run_id": run_id},
    )
    return challenge
