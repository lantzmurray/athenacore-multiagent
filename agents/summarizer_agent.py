"""
Summarizer Agent - Condenses accumulated knowledge into bullet summaries.

This agent reviews the shared topic log and creates concise
summaries of all accumulated knowledge.
"""

from .base import call_llm, format_topic_log, log_agent_response


def run(topic: str, research_brief: str, run_id: str = "") -> str:
    """
    Generate a summary of all accumulated topic knowledge.

    Args:
        topic: The research topic
        research_brief: The strategic question or brief
        run_id: Collaboration run identifier for log inspection

    Returns:
        A condensed summary in bullet points
    """
    memory = format_topic_log(topic, limit=8)
    prompt = f"""You are the Summarizer Agent for AthenaCore.

Topic: {topic}
Research brief: {research_brief}

Shared topic memory:
{memory or "No collaboration history yet."}

Turn the collaboration so far into a concise working summary for the team.

Use this format:
- Executive summary:
- Key takeaways:
- Decisions or tradeoffs to evaluate next:"""
    summary = call_llm(prompt)
    log_agent_response(
        topic,
        "Summarizer Agent",
        summary,
        {"kind": "analysis", "run_id": run_id},
    )
    return summary
