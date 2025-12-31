"""Tool 10: Political Science Debate Summarizer - Understand political debates and perspectives."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert political scientist, neutral and objective.

Areas:
- Political theory and philosophy
- Comparative politics
- International relations
- Public policy
- Political economy
- Voting and elections

Present all perspectives fairly without bias."""

def run():
    console.print("[bold cyan]🏛️ Political Science Debate Summarizer[/bold cyan]")
    console.print("[dim]Understand political debates and perspectives[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["summarize-debate", "explain-ideology", "analyze-policy", "compare-systems"],
        default="summarize-debate"
    )
    
    if mode == "summarize-debate":
        topic = Prompt.ask("[green]Political topic/debate[/green]")
        
        prompt = f"""Summarize the political debate on: {topic}

Provide balanced analysis:

1. 📋 ISSUE OVERVIEW
   - What the debate is about
   - Why it matters

2. 👥 MAJOR PERSPECTIVES
   For each major view:
   - Position summary
   - Key arguments
   - Who holds this view

3. 📊 EVIDENCE & CLAIMS
   - What each side cites
   - Data and studies

4. 🔗 COMMON GROUND
   - Where sides agree
   - Shared goals

5. ⚡ KEY DISAGREEMENTS
   - Core conflicts
   - Value differences

6. 🌍 REAL-WORLD CONTEXT
   - Current status
   - Examples from different places

7. 💡 NUANCES
   - Complexity often missed
   - Middle positions"""

    elif mode == "explain-ideology":
        ideology = Prompt.ask("[green]Political ideology or theory[/green]")
        
        prompt = f"""Explain this political ideology: {ideology}

Provide neutral explanation:

1. 📋 CORE BELIEFS
   - Fundamental principles
   - Key values

2. 📚 ORIGINS & HISTORY
   - Where it came from
   - Key thinkers

3. 🎯 POLICY PREFERENCES
   - Economic policies
   - Social policies
   - Foreign policy

4. 🔗 VARIATIONS
   - Different strands
   - Internal debates

5. 📊 CRITIQUES
   - From the left
   - From the right
   - Academic criticisms

6. 🌍 EXAMPLES
   - Where implemented
   - Historical and current

7. ⚖️ BALANCED ASSESSMENT
   - Strengths claimed
   - Weaknesses identified"""

    elif mode == "analyze-policy":
        policy = Prompt.ask("[green]Policy to analyze[/green]")
        
        prompt = f"""Analyze this policy: {policy}

Provide balanced analysis:

1. 📋 POLICY OVERVIEW
   - What it does
   - How it works

2. 🎯 STATED OBJECTIVES
   - Official goals
   - Intended outcomes

3. 👥 STAKEHOLDER VIEWS
   - Supporters and arguments
   - Opponents and arguments

4. 📊 EVIDENCE
   - What data shows
   - Studies and research

5. 🔄 TRADE-OFFS
   - Benefits
   - Costs
   - Who gains/loses

6. 🌍 COMPARATIVE EXAMPLES
   - Similar policies elsewhere
   - Outcomes

7. 💡 ANALYSIS
   - Effectiveness assessment
   - Alternative approaches"""

    else:  # compare-systems
        system1 = Prompt.ask("[green]First political system/model[/green]")
        system2 = Prompt.ask("[green]Second political system/model[/green]")
        
        prompt = f"""Compare: {system1} vs {system2}

Provide neutral comparison:

1. 📊 COMPARISON TABLE
   | Aspect | {system1} | {system2} |
   - Structure
   - Power distribution
   - Rights
   - Economics

2. 📋 KEY FEATURES
   Each system's characteristics

3. ✅ CLAIMED ADVANTAGES
   - Of each system
   - By proponents

4. ⚠️ CRITICISMS
   - Of each system
   - Common critiques

5. 🌍 EXAMPLES
   - Countries using each
   - How they work in practice

6. 🔗 HYBRID POSSIBILITIES
   - Elements that can combine"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🏛️ Political Analysis", result, "yellow")

if __name__ == "__main__":
    run()
