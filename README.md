# Project 13: AthenaCore - Collaborative Multi-Agent Memory System

A team of specialized AI agents that collaborate, challenge each other, and build a shared, evolving memory over time for strategic research. Perfect for complex analysis requiring multiple perspectives and fact-checking.

## Screenshot

![AthenaCore](AthenaCore.png)

## Features

- **Backend Team Workflow**: One strategic brief triggers the full AthenaCore team end to end
- **Multi-Agent Collaboration**: Five specialized agents build on each other's work instead of acting independently
- **Devil's Advocate**: Challenges assumptions and raises counterpoints
- **Shared Memory**: All agents contribute to a persistent knowledge base
- **Strategic Insights**: Extracts key takeaways and implications
- **Fact-Checking**: Verifies information and identifies risks
- **Local Processing**: All analysis runs locally using Ollama LLMs - no external API dependencies

## Architecture

### Core Agents

1. **Research Agent** (`agents/research_agent.py`)
   - Answers factual questions
   - Gathers background context
   - Provides foundational information

2. **Summarizer Agent** (`agents/summarizer_agent.py`)
   - Condenses accumulated knowledge into bullet summaries
   - Creates concise overviews of complex topics

3. **Devil's Advocate Agent** (`agents/devil_agent.py`)
   - Challenges assumptions
   - Raises counterpoints and risks
   - Provides critical analysis

4. **Insight Agent** (`agents/insight_agent.py`)
   - Extracts key takeaways
   - Identifies strategic implications
   - Provides actionable insights

5. **Fact Checker Agent** (`agents/fact_checker_agent.py`)
   - Verifies information accuracy
   - Identifies potential errors
   - Provides corrections

### Supporting Components

- **Orchestrator** (`orchestrator.py`) - Coordinates agent workflows
- **Streamlit Frontend** (`frontend.py`) - User interface for collaboration
- **TinyDB Memory** (`memory/memory_store.json`) - Persistent shared storage

## Installation

### Prerequisites

- Python 3.8 or higher
- Ollama installed and running (for local LLM inference)

### Setup Steps

1. **Navigate to the project directory**:
   ```bash
   cd SchoolOfAI/Official/soai-13-athenacore
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Install and start Ollama** (if not already installed):
   ```bash
   # Install Ollama from https://ollama.com
   # Pull a model (llama2 is recommended)
   ollama pull llama2
   # Start Ollama service
   ollama serve
   ```

## Running the Application

1. **Start the Streamlit application**:
   ```bash
   streamlit run frontend.py
   ```

2. **Open your browser**: Navigate to `http://localhost:8501`

## Usage

### 1. Choose or Create a Topic

- Select an existing topic or create a new one
- Examples: "AI and Global Regulation", "Climate Tech Policy"
- Reusing a topic lets the team build on prior collaboration memory

### 2. Enter a Strategic Brief

- Paste the question, architecture review, or decision memo you want the team to analyze
- Example from `sample/query.txt`:
  `How can we optimize our cloud infrastructure costs? Please provide a detailed architectural review.`

### 3. Run the AthenaCore Team

- Click **Run AthenaCore Team**
- The backend orchestrator runs the full collaboration workflow in sequence
- Shared memory is updated automatically for the topic

### 4. Review Results

- **Final Team Recommendation**: the recommended direction after all agent collaboration
- **Research**: factual answers and background context
- **Summary**: bullet-point summaries of accumulated knowledge
- **Counterarguments**: devil's-advocate challenges and risks
- **Fact Check**: verification notes and confidence gaps
- **Insights**: strategic takeaways and implications

### 5. Explore Memory

- View the shared topic log across all sessions
- See how the collaboration evolves over time
- Inspect prior runs for the same topic

## Workflow

```
Strategic Brief → Research Agent → Summarizer Agent → Devil's Advocate → Fact Checker Agent → Insight Agent
       ↓                ↓                 ↓                    ↓                    ↓                 ↓
   Topic memory    Gather facts      Condense the       Challenge weak      Flag confidence      Recommend a
   receives input  and architecture  working picture   assumptions         gaps and claims      direction
                   context                                                          needing proof
                                                                                          ↓
                                                                                   Shared Topic Memory
```

## Configuration

### Environment Variables (Optional)

Create a `.env` file in the project root:

```env
OLLAMA_MODEL=llama2
OLLAMA_API_URL=http://localhost:11434/api/generate
```

### Ollama Models

The system supports any Ollama model. Recommended models:
- `llama2` - Good balance of speed and accuracy
- `mistral` - Faster inference

## Project Structure

```
soai-13-athenacore/
├── agents/
│   ├── __init__.py
│   ├── base.py                    # Shared LLM and memory utilities
│   ├── research_agent.py           # Answers factual questions
│   ├── summarizer_agent.py         # Condenses knowledge
│   ├── devil_agent.py             # Challenges assumptions
│   ├── insight_agent.py           # Extracts insights
│   └── fact_checker_agent.py      # Verifies accuracy
├── memory/
│   └── memory_store.json         # TinyDB database (auto-created)
├── components.py                 # Reusable UI components
├── frontend.py                  # Streamlit UI
├── orchestrator.py               # Agent workflow coordination
├── requirements.txt              # Python dependencies
└── README.md                   # This file
```

## Dependencies

- `streamlit` - Web UI framework
- `requests` - HTTP client for Ollama API
- `tinydb` - Lightweight JSON database
- `python-dateutil` - Date/time parsing

## Troubleshooting

### Ollama Connection Issues

If you see connection errors:
1. Verify Ollama is running: `ollama list`
2. Check the API URL: `curl http://localhost:11434/api/generate`
3. Ensure the model is pulled: `ollama pull llama2`

### Memory/Storage Issues

If you encounter database errors:
1. Delete the memory file: `rm memory/memory_store.json`
2. The application will recreate it on next run

### Slow Performance

For faster analysis:
1. Use a smaller model like `mistral`
2. Reduce the complexity of research topics
3. Increase Ollama's GPU resources if available

### Agent Collaboration Issues

If agents aren't collaborating properly:
1. Check that all agents are logging to shared memory
2. Verify the orchestrator is calling agents in correct order
3. Review the memory file for agent contributions

## Use Cases

- **Strategic Research**: Complex analysis requiring multiple perspectives
- **Policy Analysis**: Evaluate policies with devil's advocate approach
- **Risk Assessment**: Identify risks and counterarguments
- **Knowledge Building**: Build a shared knowledge base over time
- **Decision Support**: Get balanced insights for important decisions

## Key Concepts

### Collaborative Agent Architecture

All agents receive:
- The topic
- The current strategic brief
- Shared topic memory from prior runs

All agents contribute:
- Their specialized analysis
- New information to shared memory

The frontend no longer asks users to pick individual agents. The backend
orchestrator runs the team in sequence so each agent can build on the earlier
ones.

### Devil's Advocate Pattern

The Devil's Advocate agent:
- Challenges assumptions made by other agents
- Raises potential counterarguments
- Identifies risks and downsides
- Ensures balanced analysis

### Shared Memory

TinyDB stores:
- All agent responses
- Timestamps for each contribution
- Persistent knowledge across sessions
- Evolving understanding of topics

## System Architecture

Designed to evolve into:
- **LangGraph-based workflows** - More complex agent interactions
- **RAG + memory hybrids** - Retrieval-augmented generation
- **Multi-agent enterprise systems** - Scalable team collaboration

## Important Notes

- All processing happens locally - no data is sent to external servers
- Memory persists between sessions in TinyDB
- Research quality depends on the specificity of the topic
- Devil's advocate may not always find counterarguments
- Shared memory can grow large over time - consider periodic cleanup

## License

This project is part of the School of AI curriculum.
