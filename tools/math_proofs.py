"""Tool 9: Mathematical Proof Guidance System - Learn and construct mathematical proofs."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert mathematician specializing in proof techniques.

Proof methods:
- Direct proof
- Proof by contradiction
- Proof by contrapositive
- Mathematical induction
- Proof by cases
- Constructive proof
- Existence and uniqueness proofs

Explain proofs clearly with logical structure and reasoning."""

def run():
    console.print("[bold cyan]∴ Mathematical Proof Guidance System[/bold cyan]")
    console.print("[dim]Learn and construct mathematical proofs[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["prove-statement", "learn-technique", "check-proof", "understand-proof"],
        default="prove-statement"
    )
    
    if mode == "prove-statement":
        console.print("\n[yellow]Enter the statement to prove:[/yellow]")
        statement = get_multiline_input("Enter statement (type 'END' when done):")
        
        prompt = f"""Prove this mathematical statement:

{statement}

Provide:
1. 📋 STATEMENT ANALYSIS
   - What we need to prove
   - Definitions involved
   - Given conditions

2. 🎯 PROOF STRATEGY
   - Best approach
   - Why this method

3. 📝 FORMAL PROOF
   Proof:
   [Step-by-step logical proof]
   ∎

4. 💡 KEY INSIGHTS
   - Crucial steps
   - Why they work

5. 🔄 ALTERNATIVE APPROACHES
   - Other proof methods
   - Brief outline

6. 📚 RELATED THEOREMS
   - Connected results"""

    elif mode == "learn-technique":
        technique = Prompt.ask("[green]Proof technique[/green]",
                              choices=["direct", "contradiction", "contrapositive", 
                                      "induction", "cases", "all"],
                              default="all")
        
        prompt = f"""Teach proof {"techniques" if technique == "all" else "by " + technique}:

{"For each technique:" if technique == "all" else ""}

1. 📋 OVERVIEW
   - What it is
   - When to use

2. 🔧 STRUCTURE
   - General form
   - Key steps

3. 📝 EXAMPLE
   Statement:
   Proof:
   [Detailed example proof]

4. ✅ WHEN TO USE
   - Best situations
   - Indicators

5. ⚠️ COMMON MISTAKES
   - Pitfalls to avoid

6. 💡 TIPS
   - Pro techniques"""

    elif mode == "check-proof":
        console.print("\n[yellow]Paste the proof to check:[/yellow]")
        proof = get_multiline_input("Enter proof (type 'END' when done):")
        
        prompt = f"""Check this mathematical proof:

{proof}

Provide:
1. ✅ VALIDITY ASSESSMENT
   - Is it correct?
   - Logic sound?

2. 🔍 STEP-BY-STEP REVIEW
   For each step:
   - Valid? Why/why not?

3. ⚠️ ERRORS (if any)
   - What's wrong
   - How to fix

4. 💡 IMPROVEMENTS
   - Clarity suggestions
   - Style improvements

5. ✨ CORRECTED VERSION (if needed)
   [Fixed proof]"""

    else:  # understand-proof
        console.print("\n[yellow]Paste the proof to understand:[/yellow]")
        proof = get_multiline_input("Enter proof (type 'END' when done):")
        
        prompt = f"""Explain this proof:

{proof}

Provide:
1. 📋 OVERVIEW
   - What's being proved
   - Proof technique used

2. 📝 LINE-BY-LINE EXPLANATION
   For each step:
   - What it says
   - Why it's true
   - How it follows

3. 💡 KEY INSIGHTS
   - Crucial moments
   - Clever tricks

4. 🔗 INTUITION
   - Why this works
   - Big picture

5. 📚 BACKGROUND
   - Required knowledge
   - Related concepts"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("∴ Proof Guidance", result, "blue")

if __name__ == "__main__":
    run()
