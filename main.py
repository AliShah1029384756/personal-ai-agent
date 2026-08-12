#!/usr/bin/env python3
"""
Personal AI Agent - CLI Entry Point
A free multi-tool agent built with LangGraph + Groq
"""

import uuid
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import Prompt

from agent import create_agent

console = Console()

def print_banner():
    banner = """
╔══════════════════════════════════════════════════════╗
║           Personal AI Agent                          ║
║     LangGraph + Groq  |  100% Free Stack             ║
╚══════════════════════════════════════════════════════╝
    """
    console.print(banner, style="bold cyan")
    console.print("Type your message. Type 'exit' or 'quit' to stop.\n", style="dim")

def main():
    print_banner()

    try:
        agent = create_agent()
    except ValueError as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
        return

    # Unique thread for memory in this session
    thread_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": thread_id}}

    while True:
        try:
            user_input = Prompt.ask("[bold green]You[/bold green]")
        except (KeyboardInterrupt, EOFError):
            console.print("\n[dim]Goodbye![/dim]")
            break

        if user_input.strip().lower() in {"exit", "quit", "q", "bye"}:
            console.print("[dim]Goodbye! Have a great day.[/dim]")
            break

        if not user_input.strip():
            continue

        console.print("[dim]Thinking...[/dim]")

        try:
            result = agent.invoke(
                {"messages": [{"role": "user", "content": user_input}]},
                config=config,
            )

            # Get the last AI message
            last_message = result["messages"][-1]
            content = last_message.content

            console.print()
            console.print(Panel(
                Markdown(content) if content else "(No response)",
                title="[bold blue]Agent[/bold blue]",
                border_style="blue",
            ))
            console.print()

        except Exception as e:
            console.print(f"[bold red]Error:[/bold red] {str(e)}")
            console.print("[dim]Try again or check your API key / internet.[/dim]\n")

if __name__ == "__main__":
    main()
