"""Tool 15: Engineering Design Principle Coach - Master engineering design principles."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert engineering educator covering all disciplines.

Design principles:
- Function before form
- Simplicity and elegance
- Safety and reliability
- Efficiency and optimization
- Sustainability
- Manufacturability
- Cost-effectiveness

Cover: mechanical, electrical, civil, chemical, software engineering principles."""

def run():
    console.print("[bold cyan]⚙️ Engineering Design Principle Coach[/bold cyan]")
    console.print("[dim]Master engineering design principles[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["explain-principle", "review-design", "solve-problem", "compare-approaches"],
        default="explain-principle"
    )
    
    discipline = Prompt.ask("[green]Engineering discipline[/green]",
                           choices=["mechanical", "electrical", "civil", "software", 
                                   "chemical", "general"],
                           default="general")
    
    if mode == "explain-principle":
        principle = Prompt.ask("[green]Design principle or concept[/green]")
        
        prompt = f"""Explain this engineering principle: {principle}

Discipline: {discipline}

Provide:
1. 📋 PRINCIPLE OVERVIEW
   - Definition
   - Why it matters

2. 🔬 THEORETICAL BASIS
   - Underlying theory
   - Mathematical foundations

3. 🎯 APPLICATION
   - How to apply it
   - Design guidelines

4. 💡 EXAMPLES
   - Real-world examples
   - Case studies

5. ⚠️ COMMON MISTAKES
   - What to avoid
   - Pitfalls

6. 🔗 RELATED PRINCIPLES
   - Connected concepts
   - Trade-offs

7. ✅ BEST PRACTICES
   - Guidelines
   - Rules of thumb"""

    elif mode == "review-design":
        console.print("\n[yellow]Describe your design:[/yellow]")
        design = get_multiline_input("Enter design (type 'END' when done):")
        
        prompt = f"""Review this engineering design:

Discipline: {discipline}
Design:
{design}

Provide:
1. 📊 DESIGN ASSESSMENT
   - Overall evaluation
   - Strengths

2. ✅ PRINCIPLES FOLLOWED
   - Good design decisions
   - Why they work

3. ⚠️ CONCERNS
   - Potential issues
   - Missing considerations

4. 🔧 RECOMMENDATIONS
   - Improvements
   - Optimizations

5. 🎯 CRITICAL REVIEW
   - Safety considerations
   - Reliability concerns
   - Efficiency analysis

6. 💡 SUGGESTIONS
   - Alternative approaches
   - Enhancements"""

    elif mode == "solve-problem":
        console.print("\n[yellow]Describe the design problem:[/yellow]")
        problem = get_multiline_input("Enter problem (type 'END' when done):")
        
        prompt = f"""Solve this engineering design problem:

Discipline: {discipline}
Problem:
{problem}

Provide:
1. 📋 PROBLEM ANALYSIS
   - Requirements
   - Constraints
   - Objectives

2. 🎯 DESIGN APPROACH
   - Methodology
   - Key principles to apply

3. 💡 SOLUTION CONCEPTS
   For each concept:
   - Description
   - Advantages
   - Disadvantages

4. ⚖️ EVALUATION
   - Criteria
   - Comparison

5. ✅ RECOMMENDED SOLUTION
   - Best approach
   - Rationale
   - Implementation notes

6. 🔧 REFINEMENT
   - Optimization
   - Next steps"""

    else:  # compare-approaches
        approach1 = Prompt.ask("[green]First approach/method[/green]")
        approach2 = Prompt.ask("[green]Second approach/method[/green]")
        
        prompt = f"""Compare engineering approaches:

Discipline: {discipline}
Approach 1: {approach1}
Approach 2: {approach2}

Provide:
1. 📊 COMPARISON TABLE
   | Criterion | {approach1} | {approach2} |
   - Cost
   - Complexity
   - Reliability
   - Efficiency
   - Scalability

2. 🎯 WHEN TO USE EACH
   - Best scenarios for each
   - Requirements favoring each

3. ⚖️ TRADE-OFFS
   - What each sacrifices
   - What each gains

4. 🔗 HYBRID OPTIONS
   - Combining approaches
   - Best of both

5. 💡 RECOMMENDATION
   - Context-dependent guidance"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("⚙️ Engineering Coach", result, "blue")

if __name__ == "__main__":
    run()
