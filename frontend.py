"""
Frontend for AthenaCore Multi-Agent Collaboration System.

A Streamlit web interface that allows users to:
1. Select or create research topics
2. Run the full AthenaCore team on a strategic brief
3. View the shared topic log showing all agent contributions

The frontend communicates with agents directly via the orchestrator.
"""

import os
import sys
from pathlib import Path

import streamlit as st
from orchestrator import Orchestrator
from agents.base import get_all_topics, get_topic_log

PACKAGE_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if PACKAGE_ROOT not in sys.path:
    sys.path.insert(0, PACKAGE_ROOT)

from components import render_app_footer, run_with_status_updates

SAMPLE_QUERY_PATH = Path(__file__).resolve().parent / "sample" / "query.txt"
try:
    SAMPLE_QUERY = SAMPLE_QUERY_PATH.read_text(encoding="utf-8").strip()
except OSError:
    SAMPLE_QUERY = (
        "How can we optimize our cloud infrastructure costs? "
        "Please provide a detailed architectural review."
    )


st.title("🧠 AthenaCore: Multi-Agent Collaboration with Memory")

st.markdown("""
AthenaCore is a collaborative AI research system where a specialized team
works together on strategic topics with shared persistent memory.

The frontend captures one strategic brief, then the backend team runs:

1. **Research Agent**: grounds the topic in facts and architecture levers
2. **Summarizer Agent**: distills the shared working picture
3. **Devil's Advocate**: pressure-tests assumptions and risks
4. **Fact Checker Agent**: flags claims that still need evidence
5. **Insight Agent**: turns the collaboration into a recommended direction
""")

all_topics = get_all_topics()

selected_topic_label = st.selectbox(
    "Choose an existing topic or start a new one",
    options=all_topics + ["New Topic"]
)

if selected_topic_label == "New Topic":
    selected_topic = st.text_input(
        "Topic Name",
        placeholder="Cloud Infrastructure Cost Optimization",
    )
else:
    selected_topic = selected_topic_label

with st.expander("Sample strategic brief"):
    st.code(SAMPLE_QUERY)

research_brief = st.text_area(
    "Strategic Brief",
    SAMPLE_QUERY if selected_topic_label == "New Topic" else "",
    height=220,
    help="Describe the question or decision you want AthenaCore to analyze.",
)

def render_topic_log(topic: str) -> None:
    """Display the full shared memory for a topic."""
    st.subheader("Shared Topic Log")
    log = get_topic_log(topic)
    if not log:
        st.info("No entries yet. Run the team to start the collaboration log.")
        return

    for entry in reversed(log):
        timestamp = entry.get("timestamp", "Earlier run").replace("T", " ")
        run_id = (entry.get("metadata") or {}).get("run_id")
        label = f"{entry['agent']} · {timestamp}"
        if run_id:
            label = f"{label} · {run_id}"
        with st.expander(label, expanded=False):
            st.markdown(entry["content"])


if st.button("Run AthenaCore Team", type="primary"):
    try:
        if not selected_topic.strip():
            st.warning("Add a topic name so the shared memory has a home.")
        elif not research_brief.strip():
            st.warning("Add a strategic brief so the team has a question to solve.")
        else:
            orchestrator = Orchestrator()
            output = run_with_status_updates(
                lambda: orchestrator.run_workflow(
                    {
                        "topic": selected_topic.strip(),
                        "research_brief": research_brief.strip(),
                    }
                ),
                start_message="AthenaCore agents are collaborating on your strategy brief..."
            )

            st.success(
                f"Collaboration complete for {output['topic']} (Run ID: {output['run_id']})"
            )
            st.subheader("Final Team Recommendation")
            st.markdown(output["final_output"])

            st.subheader("Agent Contributions")
            for agent_name, response in output["results"].items():
                with st.expander(agent_name, expanded=(agent_name == "Insight Agent")):
                    st.markdown(response)

            render_topic_log(output["topic"])
    except Exception as e:
        st.error(f"Error: {str(e)}")
        st.info("Make sure Ollama is running on port 11434")


render_app_footer()
