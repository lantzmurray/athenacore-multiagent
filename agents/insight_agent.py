"""
Insight Agent - Extracts key takeaways and strategic implications.

This agent analyzes accumulated knowledge to identify strategic
takeaways and important insights for the research topic.
"""

from .base import call_llm, log_agent_response, get_topic_log


def run(topic: str):
    """
    Extract key insights and strategic takeaways.

    Args:
        topic: The research topic

    Returns:
        Key insights and strategic implications
    """
    memory = "\n".join([m["content"] for m in get_topic_log(topic)])
    prompt = f"Extract key insights or strategic takeaways:\n\n{memory}"
    insight = call_llm(prompt)
    log_agent_response(topic, "Insight Agent", insight)
    return insight