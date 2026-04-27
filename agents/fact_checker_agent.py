"""
Fact Checker Agent - Verifies claims and identifies issues.

The Fact Checker Agent reviews content for factual accuracy,
flagging any claims that may be incorrect or require verification.
It can access previous work from shared memory.
"""

from .base import call_llm, format_topic_log, log_agent_response

def check_facts(prompt: str) -> str:
    """
    Execute a fact-checking prompt.

    Args:
        prompt: The prompt to send to the model

    Returns:
        A fact-check report with identified issues
    """
    return call_llm(prompt)

def run(topic: str, research_brief: str = "", run_id: str = "") -> str:
    """
    Execute the fact checker agent for a topic.

    Retrieves previous agent outputs and fact-checks them,
    logging results to shared memory.

    Args:
        topic: The conversation topic

    Returns:
        The fact-check report
    """
    context = format_topic_log(topic, limit=10)

    if not context:
        return "No content to fact-check yet. Run research first."

    prompt = (
        f"You are AthenaCore's Fact Checker.\n\n"
        f"Topic: {topic}\n"
        f"Research brief: {research_brief}\n\n"
        f"Shared topic memory:\n{context}\n\n"
        "Identify which claims appear well-supported, which need verification, "
        "and which sound too confident for the evidence shown.\n\n"
        "Use this format:\n"
        "- Reasonable claims:\n"
        "- Needs verification:\n"
        "- Risky or overstated claims:"
    )
    results = check_facts(prompt)
    log_agent_response(
        topic,
        "Fact Checker Agent",
        results,
        {"kind": "analysis", "run_id": run_id},
    )
    return results
