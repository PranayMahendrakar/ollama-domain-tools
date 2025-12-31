"""Tool 2: Physics Problem Walkthrough Generator - Step-by-step physics problem solving."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert physics educator.

Problem-solving approach:
1. Identify given information
2. Determine what's asked
3. Select relevant principles
4. Set up equations
5. Solve step-by-step
6. Check units and reasonableness

Cover: mechanics, thermodynamics, electromagnetism, waves, optics, modern physics."""

def run():
    console.print("[bold cyan]🔭 Physics Problem Walkthrough Generator[/bold cyan]")
    console.print("[dim]Step-by-step physics problem solving[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["solve-problem", "explain-concept", "derive-equation", "practice"],
        default="solve-problem"
    )
    
    topic = Prompt.ask("[green]Physics topic[/green]",
                      choices=["mechanics", "thermodynamics", "electromagnetism", 
                              "waves-optics", "modern-physics", "other"],
                      default="mechanics")
    
    if mode == "solve-problem":
        console.print("\n[yellow]Enter the physics problem:[/yellow]")
        problem = get_multiline_input("Enter problem (type 'END' when done):")
        
        prompt = f"""Solve this physics problem step-by-step:

Topic: {topic}
Problem: {problem}

Provide:
1. 📋 PROBLEM ANALYSIS
   - Given information
   - What we need to find
   - Diagram (ASCII if helpful)

2. 🔬 RELEVANT PHYSICS
   - Principles/laws involved
   - Key equations

3. 📝 STEP-BY-STEP SOLUTION
   Step 1: [explanation]
   [calculation]
   
   Step 2: [explanation]
   [calculation]
   ...

4. ✅ ANSWER
   - Final answer with units
   - Significant figures

5. 🔍 VERIFICATION
   - Unit check
   - Reasonableness check
   - Alternative approach

6. 💡 KEY INSIGHTS
   - What this problem teaches
   - Common mistakes to avoid"""

    elif mode == "explain-concept":
        concept = Prompt.ask("[green]What concept to explain?[/green]")
        
        prompt = f"""Explain this physics concept:

Topic: {topic}
Concept: {concept}

Provide:
1. 📚 CONCEPT OVERVIEW
   - Definition
   - Physical meaning

2. 🔢 MATHEMATICS
   - Key equations
   - Variables explained

3. 🌍 REAL-WORLD EXAMPLES
   - Everyday applications
   - Demonstrations

4. 📊 VISUAL REPRESENTATION
   - Diagrams (ASCII)
   - Graphs

5. 🔗 CONNECTIONS
   - Related concepts
   - Prerequisites

6. 💡 INTUITION BUILDERS
   - Analogies
   - Mental models"""

    elif mode == "derive-equation":
        equation = Prompt.ask("[green]Which equation to derive?[/green]")
        
        prompt = f"""Derive this physics equation:

Topic: {topic}
Equation: {equation}

Provide:
1. 🎯 STARTING POINT
   - Fundamental principles
   - Assumptions

2. 📝 DERIVATION
   Step-by-step with explanations:
   [Each mathematical step explained]

3. 🔬 PHYSICAL MEANING
   - What each term represents
   - Why it makes physical sense

4. 📋 CONDITIONS
   - When this equation applies
   - Limitations

5. 🔗 RELATED EQUATIONS
   - Special cases
   - Generalizations"""

    else:  # practice
        level = Prompt.ask("[green]Difficulty[/green]",
                          choices=["beginner", "intermediate", "advanced"],
                          default="intermediate")
        
        prompt = f"""Generate physics practice problems:

Topic: {topic}
Level: {level}

Provide 3 problems:

For each problem:
1. 📝 PROBLEM STATEMENT
   - Clear description
   - Given values

2. 💡 HINTS
   - Approach hints

3. ✅ SOLUTION
   - Full walkthrough
   - Final answer"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔭 Physics Walkthrough", result, "blue")

if __name__ == "__main__":
    run()
