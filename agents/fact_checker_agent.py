"""
Fact Checker Agent - Verifies claims and identifies issues.

The Fact Checker Agent reviews content for factual accuracy,
flagging any claims that may be incorrect or require verification.
It can access previous work from shared memory.
"""

from .base import call_llm, log_agent_response, get_topic_log

def check_facts(text: str) -> str:
    """
    Check the factual accuracy of the provided text.

    Analyzes claims and identifies potential inaccuracies,
    outdated information, or claims needing verification.

    Args:
        text: The text to fact-check

    Returns:
        A fact-check report with identified issues
    """
    prompt = (
        "Fact-check the following text and identify any potentially "
        "inaccurate or questionable claims:\n\n"
        f"{text}\n\n"
        "Format as:\n"
        "- Verified: [confirmed claims]\n"
        "- Unverified: [claims needing verification]\n"
        "- Issues: [concerns or inaccuracies]"
    )
    return call_llm(prompt)

def run(topic: str) -> str:
    """
    Execute the fact checker agent for a topic.

    Retrieves previous agent outputs and fact-checks them,
    logging results to shared memory.

    Args:
        topic: The conversation topic

    Returns:
        The fact-check report
    """
    log = get_topic_log(topic)
    context = "\n".join([entry["content"] for entry in log])

    if not context:
        return "No content to fact-check yet. Run research first."

    results = check_facts(context)
    log_agent_response(topic, "FactChecker", results)
    return results
