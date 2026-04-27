"""
Insight Agent - Extracts key takeaways and strategic implications.

This agent analyzes accumulated knowledge to identify strategic
takeaways and important insights for the research topic.
"""

from .base import call_llm, format_topic_log, log_agent_response


def run(topic: str, research_brief: str, run_id: str = "") -> str:
    """
    Extract key insights and strategic takeaways.

    Args:
        topic: The research topic
        research_brief: The strategic question or brief
        run_id: Collaboration run identifier for log inspection

    Returns:
        Key insights and strategic implications
    """
    memory = format_topic_log(topic, limit=12)
    prompt = f"""You are the Insight Agent for AthenaCore.

Topic: {topic}
Research brief: {research_brief}

Shared topic memory:
{memory or "No collaboration history yet."}

Produce the team's recommended direction after considering the research,
summary, devil's-advocate critique, and fact-check notes.

Use this structure:
1. Recommended Direction
2. Why This Direction Makes Sense
3. Tradeoffs To Accept
4. Immediate Next Steps

Keep the answer strategic, concrete, and teachable."""
    insight = call_llm(prompt)
    log_agent_response(
        topic,
        "Insight Agent",
        insight,
        {"kind": "analysis", "run_id": run_id},
    )
    return insight
