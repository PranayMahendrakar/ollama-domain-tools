"""Tool 11: Art History Style Identifier - Identify and understand art styles."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert art historian.

Cover:
- Major art movements and periods
- Style analysis and identification
- Artist techniques and materials
- Cultural and historical context
- Iconography and symbolism
- Formal analysis (line, color, composition)"""

def run():
    console.print("[bold cyan]🎨 Art History Style Identifier[/bold cyan]")
    console.print("[dim]Identify and understand art styles and movements[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["identify-style", "explain-movement", "analyze-artwork", "compare-styles"],
        default="identify-style"
    )
    
    if mode == "identify-style":
        console.print("\n[yellow]Describe the artwork:[/yellow]")
        description = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Identify the art style:

Description:
{description}

Provide:
1. 🎨 STYLE IDENTIFICATION
   - Most likely style/movement
   - Confidence level
   - Possible period

2. 🔍 IDENTIFYING FEATURES
   - Elements that indicate this style
   - Key characteristics present

3. 📚 MOVEMENT CONTEXT
   - About this style
   - Time period
   - Key artists

4. 🔗 SIMILAR STYLES
   - Related movements
   - How to distinguish

5. 💡 ADDITIONAL ANALYSIS
   - Other observations
   - What to look for"""

    elif mode == "explain-movement":
        movement = Prompt.ask("[green]Art movement or period[/green]")
        
        prompt = f"""Explain this art movement: {movement}

Provide:
1. 📋 OVERVIEW
   - Definition
   - Time period
   - Geographic origin

2. 🎨 KEY CHARACTERISTICS
   - Visual elements
   - Techniques
   - Subject matter
   - Materials

3. 👤 MAJOR ARTISTS
   - Key figures
   - Their contributions

4. 📚 HISTORICAL CONTEXT
   - Social conditions
   - Influences
   - What it responded to

5. 🖼️ FAMOUS WORKS
   - Iconic examples
   - What makes them exemplary

6. 🔗 INFLUENCE
   - What it influenced
   - Legacy

7. 💡 HOW TO RECOGNIZE
   - Quick identification tips"""

    elif mode == "analyze-artwork":
        console.print("\n[yellow]Describe the artwork to analyze:[/yellow]")
        artwork = get_multiline_input("Enter description (type 'END' when done):")
        
        artist = Prompt.ask("[green]Artist (if known)[/green]", default="unknown")
        
        prompt = f"""Analyze this artwork:

{"Artist: " + artist if artist != "unknown" else ""}
Description:
{artwork}

Provide:
1. 📋 FORMAL ANALYSIS
   - Line and shape
   - Color palette
   - Composition
   - Light and shadow
   - Texture

2. 🎯 SUBJECT MATTER
   - What's depicted
   - Iconography

3. 🎨 STYLE & TECHNIQUE
   - Artistic approach
   - Methods used

4. 💭 INTERPRETATION
   - Meaning and symbolism
   - Artist's intent

5. 🌍 CONTEXT
   - Historical context
   - Cultural significance

6. 📚 CONNECTIONS
   - Related works
   - Influences"""

    else:  # compare-styles
        style1 = Prompt.ask("[green]First art style/movement[/green]")
        style2 = Prompt.ask("[green]Second art style/movement[/green]")
        
        prompt = f"""Compare: {style1} and {style2}

Provide:
1. 📊 COMPARISON TABLE
   | Aspect | {style1} | {style2} |
   - Time period
   - Key features
   - Techniques
   - Subject matter

2. 🎨 VISUAL DIFFERENCES
   - How they look different
   - Key distinguishing features

3. 🔗 CONNECTIONS
   - Historical relationship
   - Influences between them

4. 👤 REPRESENTATIVE ARTISTS
   - From each movement

5. 💡 IDENTIFICATION TIPS
   - How to tell them apart"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎨 Art History Analysis", result, "magenta")

if __name__ == "__main__":
    run()
