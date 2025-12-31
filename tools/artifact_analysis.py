"""Tool 14: Cultural Artifact Analysis Guide - Analyze cultural artifacts and objects."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in material culture, anthropology, and museum studies.

Analysis framework:
- Physical description
- Cultural context
- Function and use
- Symbolism and meaning
- Production and materials
- Historical significance
- Comparative analysis"""

def run():
    console.print("[bold cyan]🏺 Cultural Artifact Analysis Guide[/bold cyan]")
    console.print("[dim]Analyze cultural artifacts and material culture[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["analyze-artifact", "cultural-context", "compare-artifacts", "identify-origin"],
        default="analyze-artifact"
    )
    
    if mode == "analyze-artifact":
        console.print("\n[yellow]Describe the artifact:[/yellow]")
        artifact = get_multiline_input("Enter description (type 'END' when done):")
        
        culture = Prompt.ask("[green]Culture/origin (if known)[/green]", default="unknown")
        
        prompt = f"""Analyze this cultural artifact:

{"Culture: " + culture if culture != "unknown" else ""}
Description:
{artifact}

Provide:
1. 📋 PHYSICAL ANALYSIS
   - Materials
   - Dimensions (if estimable)
   - Construction technique
   - Condition indicators

2. 🎯 FUNCTION
   - Primary use
   - Secondary uses
   - Who used it

3. 🌍 CULTURAL CONTEXT
   - Cultural significance
   - Role in society
   - Associated practices

4. 💎 SYMBOLISM
   - Symbolic meanings
   - Iconography
   - Cultural messages

5. 📚 HISTORICAL CONTEXT
   - Time period
   - Historical events
   - Evolution of type

6. 🔗 COMPARATIVE
   - Similar artifacts
   - Regional variations

7. 💡 SIGNIFICANCE
   - Why it matters
   - What it tells us"""

    elif mode == "cultural-context":
        object_type = Prompt.ask("[green]Type of object[/green]")
        culture = Prompt.ask("[green]Culture or region[/green]")
        
        prompt = f"""Explain the cultural context of {object_type} in {culture}:

Provide:
1. 📋 OVERVIEW
   - Role of these objects
   - Cultural importance

2. 🎯 FUNCTIONS
   - Practical uses
   - Ritual/ceremonial uses
   - Social functions

3. 🏛️ CULTURAL MEANING
   - Symbolism
   - Associated beliefs
   - Social significance

4. 👥 SOCIAL CONTEXT
   - Who makes them
   - Who uses them
   - Status associations

5. 📚 HISTORICAL DEVELOPMENT
   - Origins
   - Evolution
   - Changes over time

6. 🌍 CONTEMPORARY CONTEXT
   - Modern significance
   - Preservation
   - Living traditions"""

    elif mode == "compare-artifacts":
        console.print("\n[yellow]Describe artifacts to compare:[/yellow]")
        artifacts = get_multiline_input("Enter descriptions (type 'END' when done):")
        
        prompt = f"""Compare these cultural artifacts:

{artifacts}

Provide:
1. 📊 COMPARISON TABLE
   | Aspect | Artifact 1 | Artifact 2 |
   - Materials
   - Function
   - Style
   - Cultural context

2. 🔗 SIMILARITIES
   - Shared features
   - Common functions
   - Cultural parallels

3. ⚡ DIFFERENCES
   - Distinctive features
   - Different purposes
   - Cultural variations

4. 💡 ANALYSIS
   - What comparisons reveal
   - Cultural connections
   - Insights"""

    else:  # identify-origin
        console.print("\n[yellow]Describe the artifact to identify:[/yellow]")
        artifact = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Identify the likely origin of this artifact:

{artifact}

Provide:
1. 🔍 ANALYSIS
   - Key identifying features
   - Diagnostic elements

2. 🌍 POSSIBLE ORIGINS
   - Most likely culture/region
   - Confidence level
   - Alternative possibilities

3. 📅 TIME PERIOD
   - Estimated date range
   - Dating evidence

4. 📋 REASONING
   - Why this identification
   - Comparative evidence

5. ⚠️ UNCERTAINTIES
   - What's not clear
   - Need more information

6. 💡 VERIFICATION
   - How to confirm
   - Expert consultation needed"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🏺 Artifact Analysis", result, "yellow")

if __name__ == "__main__":
    run()
