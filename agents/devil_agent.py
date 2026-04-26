"""
Devil's Advocate Agent - Challenges assumptions and raises counterpoints.

This agent reviews accumulated knowledge and identifies risks,
missing considerations, and counterarguments.
"""

from .base import call_llm, log_agent_response, get_topic_log


def run(topic: str):
    """
    Generate devil's advocate critique of the topic.

    Args:
        topic: The research topic

    Returns:
        A critique raising counterarguments and risks
    """
    memory = "\n".join([m["content"] for m in get_topic_log(topic)])
    prompt = (
        "Based on the following content, play devil's advocate and raise "
        "counterarguments, risks, or missing considerations:\n\n"
        f"{memory}"
    )
    challenge = call_llm(prompt)
    log_agent_response(topic, "Devil's Advocate", challenge)
    return challenge