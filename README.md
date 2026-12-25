# Personal AI Agent

> **Browser preview:** [Offline agent-workflow preview](https://alishah1029384756.github.io/AliShah1029384756/demos/personal-ai-agent/) — standalone sample-data preview; not connected to the original backend.


A multi-tool AI-agent prototype built with **LangGraph** + **Groq**, designed to use locally run tools alongside a hosted LLM.

Provider free-tier availability and limits can change; external LLM calls require a valid Groq API key.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Agent-purple)](https://langchain-ai.github.io/langgraph/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## Features

- **Web Search** (DuckDuckGo – completely free, no API key)
- **Wikipedia Search** (reliable knowledge & summaries)
- **Calculator** (AST-based arithmetic evaluation; input/resource limits have not been fully hardened)
- **Current Time & Date** (timezone aware, default Pakistan)
- **Experimental Python snippet execution** (restricted builtins, but **not a secure sandbox**; never run untrusted code)
- **Conversation Memory** (session-level via LangGraph checkpointer)
- Clean CLI interface with rich formatting
- Groq free tier (extremely fast inference)

## Tech Stack

| Component       | Choice                          |
|-----------------|---------------------------------|
| Framework       | LangGraph (ReAct agent)         |
| LLM             | Groq (Llama 3.3 70B versatile)  |
| Tools           | LangChain custom tools          |
| Interface       | CLI (Rich library)              |
| Memory          | LangGraph MemorySaver           |
| Cost            | Free-tier oriented; provider quotas and availability apply |

## Architecture (Simple View)

```text
User Message
     │
     ▼
┌─────────────────────┐
│   LangGraph Agent   │  ← ReAct loop (Reason + Act)
│  (create_react_agent)│
└─────────┬───────────┘
          │
    ┌─────┴─────┐
    │           │
    ▼           ▼
 Tool Call   Direct Answer
    │
    ▼
┌──────────────────┐
│   Tools Layer    │
│ • web_search     │
│ • wikipedia      │
│ • calculator     │
│ • get_time       │
│ • run_code       │
└────────┬─────────┘
         │
         ▼
  Tool Result → back to LLM → Final Answer
```

This follows the classic **ReAct** pattern used in modern AI agents.

## Quick Start

### 1. Clone the repo

```bash
git clone https://github.com/AliShah1029384756/personal-ai-agent.git
cd personal-ai-agent
```

### 2. Create virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Get free Groq API Key

1. Go to [https://console.groq.com](https://console.groq.com)
2. Sign up / Login (no credit card needed for free tier)
3. Create an API Key
4. Copy the key

### 5. Setup environment

```bash
cp .env.example .env
```

Open `.env` and paste your key:

```
GROQ_API_KEY=gsk_your_key_here
```

### 6. Run the agent

```bash
python main.py
```

## Example Conversation

```
You: What is 25 * 48 + 17?
Agent: 1217

You: What is the current time in Pakistan?
Agent: 2026-08-12 12:40:00 PKT ...

You: Search for latest news about LangGraph
Agent: [uses web_search and summarizes]

You: Tell me about the history of Pakistan from Wikipedia
Agent: [uses wikipedia_search]

You: Write a python function that reverses a string and test it with "hello"
Agent: [writes code + executes it safely]
```

## Project Structure

```text
personal-ai-agent/
├── main.py              # CLI entry point (Rich UI)
├── agent/
│   ├── __init__.py
│   ├── graph.py         # LangGraph agent + memory setup
│   ├── tools.py         # All tools definitions
│   └── prompts.py       # System prompt
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

## How it works

1. User sends a message
2. LangGraph ReAct agent reasons about the query
3. If a tool is needed → tool is called
4. Tool result is fed back to the LLM
5. Final answer is generated and shown

The agent automatically decides **when** to use tools and **which** tool to use.

## Free Limits & Notes

- Groq may offer free-tier access subject to current provider quotas, eligibility and availability
- DuckDuckGo + Wikipedia require no API keys
- The CLI and local tools run locally; search tools require network access and LLM calls use Groq
- Never commit your real `.env` file (it is already in `.gitignore`)

## Future Improvements

- Persistent memory (SQLite)
- More tools (basic file ops, weather)
- Streaming responses
- Optional simple web UI (Streamlit / Gradio – still free)
- Better logging & error handling

## Author

**Syed Muhammad Ali Naqvi**  
FAST-NUCES BSCS Graduate (2022–2026)  
GitHub: [AliShah1029384756](https://github.com/AliShah1029384756)

---

Built for learning and portfolio; external services remain subject to their own terms and limits.

## Portfolio Links

- **Interactive demo:** https://alishah1029384756.github.io/AliShah1029384756/demos/personal-ai-agent/ — standalone browser preview. Check the demo page for its scope and simulation disclosures.
- **Case study:** https://alishah1029384756.github.io/AliShah1029384756/projects/personal-ai-agent.html
- **Portfolio projects page:** https://alishah1029384756.github.io/AliShah1029384756/projects.html
- **All project demos:** https://alishah1029384756.github.io/AliShah1029384756/demos/

## Portfolio Links

- **Interactive demo:** https://alishah1029384756.github.io/AliShah1029384756/demos/personal-ai-agent/ — standalone browser preview; see its page for scope and simulation disclosures.
- **Case study:** https://alishah1029384756.github.io/AliShah1029384756/projects/personal-ai-agent.html
- **Portfolio projects page:** https://alishah1029384756.github.io/AliShah1029384756/projects.html
- **All project demos:** https://alishah1029384756.github.io/AliShah1029384756/demos/
