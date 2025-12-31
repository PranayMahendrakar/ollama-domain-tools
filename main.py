#!/usr/bin/env python3
"""
Ollama Domain-Specific Tools - 15 AI-Powered Subject Experts
Run: python main.py
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import IntPrompt

console = Console()

TOOLS = {
    1: ("Chemistry Formula Explainer", "tools.chemistry_explainer", "Understand chemical formulas and reactions"),
    2: ("Physics Problem Walkthrough", "tools.physics_walkthrough", "Step-by-step physics problem solving"),
    3: ("Historical Document Context", "tools.history_context", "Understand documents in historical context"),
    4: ("Literary Analysis Assistant", "tools.literary_analysis", "Analyze literature with depth"),
    5: ("Biological Classification Helper", "tools.bio_classification", "Understand taxonomy and classification"),
    6: ("Geography Interpreter", "tools.geography_interpreter", "Analyze geographic data and patterns"),
    7: ("Psychology Concept Clarifier", "tools.psychology_clarifier", "Understand psychological concepts"),
    8: ("Economic Data Trend Analyzer", "tools.economics_analyzer", "Analyze economic data and trends"),
    9: ("Mathematical Proof Guide", "tools.math_proofs", "Learn and construct proofs"),
    10: ("Political Science Summarizer", "tools.polisci_summarizer", "Understand political debates"),
    11: ("Art History Style Identifier", "tools.art_history", "Identify and understand art styles"),
    12: ("Medical Terminology Explainer", "tools.medical_terms", "Understand medical terms clearly"),
    13: ("Environmental Impact Tool", "tools.environmental_impact", "Analyze environmental impacts"),
    14: ("Cultural Artifact Analysis", "tools.artifact_analysis", "Analyze cultural artifacts"),
    15: ("Engineering Design Coach", "tools.engineering_coach", "Master engineering principles"),
}

def show_menu():
    console.clear()
    console.print(Panel.fit(
        "[bold cyan]🔬 Ollama Domain-Specific Tools[/bold cyan]\n"
        "[dim]15 AI-Powered Subject Matter Experts[/dim]",
        border_style="cyan"
    ))
    
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("#", style="cyan", width=4)
    table.add_column("Tool", style="green", width=35)
    table.add_column("Description", style="dim")
    
    for num, (name, _, desc) in TOOLS.items():
        table.add_row(str(num), name, desc)
    
    table.add_row("0", "Exit", "Quit the application")
    console.print(table)
    console.print()

def run_tool(choice: int):
    if choice == 0:
        console.print("[yellow]Goodbye! Keep exploring! 🔬[/yellow]")
        sys.exit(0)
    
    if choice not in TOOLS:
        console.print("[red]Invalid choice. Please try again.[/red]")
        return
    
    name, module_path, _ = TOOLS[choice]
    console.print(f"\n[bold green]Starting {name}...[/bold green]\n")
    
    try:
        module = __import__(module_path, fromlist=['run'])
        module.run()
    except ImportError as e:
        console.print(f"[red]Error loading module: {e}[/red]")
    except Exception as e:
        console.print(f"[red]Error running tool: {e}[/red]")
    
    console.print("\n[dim]Press Enter to return to menu...[/dim]")
    input()

def main():
    try:
        import ollama
        ollama.list()
        console.print("[green]✓ Ollama connected successfully[/green]\n")
    except Exception as e:
        console.print(f"[red]✗ Ollama not running. Please start Ollama first.[/red]")
        console.print(f"[dim]Run: ollama serve[/dim]\n")
        sys.exit(1)
    
    while True:
        show_menu()
        try:
            choice = IntPrompt.ask("Select a tool", default=0)
            run_tool(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Goodbye![/yellow]")
            break

if __name__ == "__main__":
    main()
