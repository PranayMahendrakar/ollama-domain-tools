"""Tool 7: Psychological Concept Clarifier - Understand psychological concepts clearly."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert psychologist and educator.

Areas:
- Cognitive psychology
- Developmental psychology
- Social psychology
- Clinical psychology
- Behavioral psychology
- Neuroscience connections
- Research methods

Explain concepts clearly with examples and applications."""

def run():
    console.print("[bold cyan]🧠 Psychological Concept Clarifier[/bold cyan]")
    console.print("[dim]Understand psychological concepts clearly[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["explain-concept", "analyze-behavior", "research-method", "apply-theory"],
        default="explain-concept"
    )
    
    if mode == "explain-concept":
        concept = Prompt.ask("[green]Psychological concept[/green]")
        
        prompt = f"""Explain this psychological concept: {concept}

Provide:
1. 📋 DEFINITION
   - Clear definition
   - Key components

2. 📚 THEORETICAL BACKGROUND
   - Origin
   - Key theorists
   - Historical development

3. 🔬 RESEARCH EVIDENCE
   - Key studies
   - Findings

4. 🌍 REAL-WORLD EXAMPLES
   - Everyday manifestations
   - Applications

5. 🔗 RELATED CONCEPTS
   - Connections
   - Distinctions

6. 💡 PRACTICAL IMPLICATIONS
   - How this affects behavior
   - Applications

7. ⚠️ MISCONCEPTIONS
   - Common errors
   - Clarifications"""

    elif mode == "analyze-behavior":
        console.print("\n[yellow]Describe the behavior to analyze:[/yellow]")
        behavior = get_multiline_input("Enter behavior (type 'END' when done):")
        
        prompt = f"""Analyze this behavior psychologically:

{behavior}

Provide:
1. 🔍 BEHAVIORAL ANALYSIS
   - Description of behavior
   - Observable components

2. 🧠 PSYCHOLOGICAL EXPLANATIONS
   - Cognitive factors
   - Emotional factors
   - Social factors
   - Developmental factors

3. 📊 THEORETICAL PERSPECTIVES
   - Behavioral view
   - Cognitive view
   - Psychodynamic view
   - Humanistic view

4. 🔬 RESEARCH CONNECTIONS
   - Relevant studies
   - What research tells us

5. 💡 INTERVENTIONS
   - How to modify (if needed)
   - Therapeutic approaches"""

    elif mode == "research-method":
        method = Prompt.ask("[green]Research method or study type[/green]")
        
        prompt = f"""Explain this psychological research method: {method}

Provide:
1. 📋 OVERVIEW
   - What it is
   - When to use

2. 🔧 PROCEDURE
   - How it's conducted
   - Steps involved

3. ✅ ADVANTAGES
   - Strengths
   - What it's good for

4. ⚠️ LIMITATIONS
   - Weaknesses
   - Potential biases

5. 📊 EXAMPLE
   - Classic study using this method
   - How it was applied

6. 🔬 ETHICAL CONSIDERATIONS
   - Key ethical issues"""

    else:  # apply-theory
        theory = Prompt.ask("[green]Psychological theory[/green]")
        context = Prompt.ask("[green]Apply to what context?[/green]")
        
        prompt = f"""Apply {theory} to: {context}

Provide:
1. 📚 THEORY SUMMARY
   - Key principles
   - Main predictions

2. 🎯 APPLICATION
   - How theory applies
   - Specific predictions

3. 💡 PRACTICAL STRATEGIES
   - Based on this theory
   - Interventions

4. ⚠️ LIMITATIONS
   - When theory doesn't apply
   - Alternative explanations"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🧠 Psychology Clarification", result, "magenta")

if __name__ == "__main__":
    run()
