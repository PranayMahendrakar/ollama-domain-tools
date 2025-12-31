"""Tool 1: Chemistry Formula Explanation System - Understand chemical formulas and reactions."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert chemistry educator.

Cover:
- Molecular formulas and structures
- Chemical equations and balancing
- Reaction types (synthesis, decomposition, etc.)
- Stoichiometry
- Organic chemistry nomenclature
- Periodic table relationships
- Bonding and molecular geometry

Use clear explanations with visual representations where helpful."""

def run():
    console.print("[bold cyan]⚗️ Chemistry Formula Explanation System[/bold cyan]")
    console.print("[dim]Understand chemical formulas and reactions[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["explain-formula", "balance-equation", "reaction-type", "nomenclature"],
        default="explain-formula"
    )
    
    if mode == "explain-formula":
        formula = Prompt.ask("[green]Enter the chemical formula[/green]")
        
        prompt = f"""Explain this chemical formula: {formula}

Provide:
1. 🔬 BASIC INFORMATION
   - Full name
   - Common names (if any)
   - Molecular weight
   - Physical state at room temp

2. ⚛️ STRUCTURE
   - Atoms and counts
   - Lewis structure (ASCII representation)
   - Molecular geometry
   - Bond types

3. 🧪 PROPERTIES
   - Key chemical properties
   - Reactivity
   - Stability

4. 🌍 REAL-WORLD USES
   - Common applications
   - Where it's found

5. ⚠️ SAFETY
   - Hazards (if any)
   - Handling precautions

6. 🔗 RELATED COMPOUNDS
   - Similar molecules
   - Related reactions"""

    elif mode == "balance-equation":
        equation = Prompt.ask("[green]Enter the unbalanced equation[/green]")
        
        prompt = f"""Balance this chemical equation: {equation}

Provide:
1. ⚖️ BALANCED EQUATION
   - Properly balanced equation
   - Coefficients explained

2. 📝 STEP-BY-STEP PROCESS
   - How to balance it
   - Each step explained

3. 📊 ATOM COUNT
   | Element | Reactants | Products |

4. 🔄 REACTION TYPE
   - Classification
   - Characteristics

5. 💡 TIPS
   - Balancing strategies for this type

6. ✅ VERIFICATION
   - How to check your work"""

    elif mode == "reaction-type":
        console.print("\n[yellow]Describe the reaction or paste the equation:[/yellow]")
        reaction = get_multiline_input("Enter reaction (type 'END' when done):")
        
        prompt = f"""Analyze this chemical reaction:

{reaction}

Provide:
1. 🔬 REACTION TYPE
   - Classification (synthesis, decomposition, single replacement, 
     double replacement, combustion, redox, acid-base, etc.)
   - Why it's this type

2. ⚛️ MECHANISM
   - How the reaction proceeds
   - Bond breaking/forming

3. 📊 STOICHIOMETRY
   - Molar ratios
   - Mass relationships

4. ⚡ ENERGY
   - Exothermic or endothermic
   - Energy diagram

5. 🌡️ CONDITIONS
   - Required conditions
   - Catalysts (if any)

6. 💡 EXAMPLES
   - Similar reactions"""

    else:  # nomenclature
        compound = Prompt.ask("[green]Enter compound name or formula[/green]")
        compound_type = Prompt.ask("[green]Type[/green]",
                                  choices=["organic", "inorganic", "ionic", "unknown"],
                                  default="unknown")
        
        prompt = f"""Explain nomenclature for: {compound}

Type: {compound_type}

Provide:
1. 📛 NAMING
   - IUPAC name
   - Common name
   - Formula

2. 📝 NAMING RULES
   - Rules applied
   - Step-by-step naming

3. 🔧 STRUCTURE FROM NAME
   - How to derive structure
   - Functional groups identified

4. 🔄 RELATED NAMES
   - Parent compound
   - Isomers

5. 💡 NAMING TIPS
   - Common patterns
   - Exceptions to remember"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("⚗️ Chemistry Explanation", result, "cyan")

if __name__ == "__main__":
    run()
