"""
Base Agent - Shared utilities for all AthenaCore agents.

This module provides common functionality used by all agents:
- LLM communication via Ollama
- TinyDB-based shared memory
- Agent response logging

All specialized agents inherit these capabilities.
"""

from datetime import datetime, timezone
import json
from typing import Any, Dict, List, Optional

import requests
from tinydb import TinyDB, Query

db = TinyDB("memory/memory_store.json")
Topic = Query()
OLLAMA_TIMEOUT_SECONDS = 1800

OLLAMA_API_URL = "http://localhost:11434/api/generate"


def _read_ollama_stream(response: requests.Response) -> str:
    """Read Ollama's streamed NDJSON chunks into one response string."""
    chunks = []
    for line in response.iter_lines(decode_unicode=True):
        if not line:
            continue
        data = json.loads(line)
        chunks.append(data.get("response", ""))
        if data.get("done"):
            break
    return "".join(chunks).strip()


def call_llm(prompt: str, model: str = "llama2") -> str:
    """
    Call LLaMA 2 or Mistral model via Ollama API.

    Args:
        prompt: The prompt to send to the model
        model: Model name (llama2 or mistral)

    Returns:
        The model's response text
    """
    with requests.post(
        OLLAMA_API_URL,
        json={
            "model": model,
            "prompt": prompt,
            "stream": True,
        },
        timeout=(10, OLLAMA_TIMEOUT_SECONDS),
        stream=True,
    ) as response:
        response.raise_for_status()
        return _read_ollama_stream(response)


def log_agent_response(
    topic: str,
    agent: str,
    content: str,
    metadata: Optional[Dict[str, Any]] = None,
) -> None:
    """
    Append an agent's response to the shared topic log.

    Args:
        topic: The research topic
        agent: Name of the agent that generated the response
        content: The response content to log
        metadata: Optional structured metadata for the entry
    """
    entry = {
        "agent": agent,
        "content": content,
        "timestamp": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "metadata": metadata or {},
    }

    if db.contains(Topic.name == topic):
        def append_entry(document: Dict[str, Any]) -> None:
            document["log"].append(entry)

        db.update(append_entry, Topic.name == topic)
    else:
        db.insert({
            "name": topic,
            "log": [entry]
        })


def get_topic_log(topic: str) -> List[Dict[str, Any]]:
    """
    Retrieve the full contribution log for a topic.

    Args:
        topic: The research topic

    Returns:
        List of log entries with 'agent' and 'content' keys
    """
    result = db.search(Topic.name == topic)
    return result[0]["log"] if result else []


def format_topic_log(
    topic: str,
    limit: Optional[int] = None,
    include_status: bool = False,
) -> str:
    """Format recent collaboration memory into a readable prompt context."""
    entries = get_topic_log(topic)
    if not include_status:
        entries = [
            entry for entry in entries
            if (entry.get("metadata") or {}).get("kind") != "status"
        ]
    if limit is not None:
        entries = entries[-limit:]

    formatted_entries = []
    for entry in entries:
        timestamp = entry.get("timestamp", "unknown time")
        run_id = (entry.get("metadata") or {}).get("run_id")
        header = f"[{timestamp}] {entry.get('agent', 'Unknown Agent')}"
        if run_id:
            header = f"{header} (run {run_id})"
        formatted_entries.append(f"{header}\n{entry.get('content', '')}")

    return "\n\n".join(formatted_entries).strip()


def get_all_topics() -> List[str]:
    """
    Get list of all topics with logged data.

    Returns:
        List of topic names
    """
    return [item["name"] for item in db.all()]
