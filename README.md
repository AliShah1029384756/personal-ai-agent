# Personal AI Agent

A clean, free, multi-tool AI agent built with **LangGraph** + **Groq**.

Perfect for portfolio / resume. 100% free tier friendly.

## Features

- **Web Search** (DuckDuckGo – free)
- **Calculator** (math expressions)
- **Current Time & Date**
- **Python Code Executor** (safe local execution)
- **Simple Conversation Memory**
- Clean CLI interface with rich formatting
- Groq free tier (blazing fast)

## Tech Stack

| Component       | Choice                  |
|-----------------|-------------------------|
| Framework       | LangGraph               |
| LLM             | Groq (Llama 3.3 / etc)  |
| Tools           | LangChain tools         |
| Interface       | CLI (Rich)              |
| Cost            | **$0**                  |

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
venv\\Scripts\\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Get free Groq API Key

1. Go to [https://console.groq.com](https://console.groq.com)
2. Sign up / Login (no credit card needed)
3. Create an API Key
4. Copy the key

### 5. Setup environment

```bash
cp .env.example .env
```

Open `.env` and paste your key:

```
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxx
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
Agent: ...

You: Search for latest news about LangGraph
Agent: [searches and summarizes]

You: Write a python function that reverses a string and test it
Agent: [writes + executes code]
```

## Project Structure

```
personal-ai-agent/
├── main.py              # CLI entry point
├── agent/
│   ├── __init__.py
│   ├── graph.py         # LangGraph agent setup
│   ├── tools.py         # All tools
│   └── prompts.py       # System prompt
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## How it works (simple)

1. User message comes in
2. LangGraph ReAct agent decides whether to use a tool or answer directly
3. Tools are executed (search / calculate / run code...)
4. Results go back to the LLM
5. Final answer is returned

This is the classic **ReAct** pattern (Reason + Act) used in modern AI agents.

## Free Limits

- Groq free tier is very generous for personal / portfolio use
- DuckDuckGo search has no key required
- Everything runs locally except the LLM calls

## Future Improvements (Phase 2+)

- Persistent memory (SQLite / file)
- More tools (GitHub, weather, Wikipedia)
- Streaming responses
- Simple web UI (Gradio / Streamlit – still free)
- Better error handling & logging

## Author

**Syed Muhammad Ali Naqvi**  
FAST University CS Student  
GitHub: [AliShah1029384756](https://github.com/AliShah1029384756)

---

Built with ❤️ for learning and portfolio.
