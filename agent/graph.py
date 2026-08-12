import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

from .tools import TOOLS
from .prompts import SYSTEM_PROMPT

load_dotenv()

def create_agent():
    """Create a LangGraph ReAct agent with tools and memory."""

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found. Please create a .env file from .env.example "
            "and add your free Groq API key from https://console.groq.com/keys"
        )

    model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

    llm = ChatGroq(
        model=model_name,
        temperature=0.3,
        api_key=api_key,
    )

    # Simple in-memory conversation memory (per session)
    memory = MemorySaver()

    agent = create_react_agent(
        model=llm,
        tools=TOOLS,
        prompt=SYSTEM_PROMPT,
        checkpointer=memory,
    )

    return agent
