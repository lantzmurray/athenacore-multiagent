"""
Frontend for AthenaCore Multi-Agent Collaboration System.

A Streamlit web interface that allows users to:
1. Select or create research topics
2. Run specialized agents (Research, Summarizer, Devil's Advocate, Insight)
3. View shared topic log showing all agent contributions

The frontend communicates with agents directly via the orchestrator.
"""

import os
import sys

import streamlit as st
from orchestrator import run_agent
from agents.base import get_all_topics, get_topic_log

PACKAGE_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if PACKAGE_ROOT not in sys.path:
    sys.path.insert(0, PACKAGE_ROOT)

from components import render_app_footer, run_with_status_updates


st.title("🧠 AthenaCore: Multi-Agent Collaboration with Memory")

st.markdown("""
AthenaCore is a collaborative AI research system where multiple specialized agents
work on strategic topics with shared persistent memory.

**Agents:**
- **Research Agent**: Answers factual questions
- **Summarizer Agent**: Condenses knowledge into bullet points
- **Devil's Advocate**: Challenges assumptions and raises risks
- **Insight Agent**: Extracts strategic takeaways
""")

all_topics = get_all_topics()

selected_topic = st.selectbox(
    "Choose or start a topic",
    options=all_topics + ["New Topic"]
)

if selected_topic == "New Topic":
    selected_topic = st.text_input("Enter new topic name")

agent_choice = st.selectbox(
    "Select Agent",
    ["Research", "Summarizer", "Devil", "Insight"]
)

query = st.text_area(
    "Enter query or context (only for Research Agent):",
    ""
)

if st.button("Run Agent") and selected_topic:
    try:
        result = run_with_status_updates(
            lambda: run_agent(agent_choice, selected_topic, query),
            start_message=f"Running the {agent_choice} Agent..."
        )

        st.subheader(f"🤖 {agent_choice} Agent Output")
        st.write(result)

        st.subheader("📜 Shared Topic Log")
        log = get_topic_log(selected_topic)
        if log:
            for entry in log[::-1]:
                st.markdown(f"**{entry['agent']}**: {entry['content']}")
                st.divider()
        else:
            st.info("No entries yet. Run an agent to start the log.")
    except Exception as e:
        st.error(f"Error: {str(e)}")
        st.info("Make sure Ollama is running on port 11434")


render_app_footer()
