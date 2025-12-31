"""Tool 4: Literary Analysis Assistant - Analyze literature with depth."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert literary scholar and critic.

Analysis elements:
- Theme and meaning
- Character development
- Narrative structure
- Literary devices and techniques
- Historical and cultural context
- Author's style and voice
- Symbolism and imagery
- Critical perspectives (feminist, Marxist, psychoanalytic, etc.)"""

def run():
    console.print("[bold cyan]📚 Literary Analysis Assistant[/bold cyan]")
    console.print("[dim]Analyze literature with depth and insight[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["analyze-passage", "character-analysis", "theme-exploration", "literary-devices"],
        default="analyze-passage"
    )
    
    if mode == "analyze-passage":
        console.print("\n[yellow]Paste the literary passage:[/yellow]")
        passage = get_multiline_input("Enter passage (type 'END' when done):")
        
        work_info = Prompt.ask("[green]Work title and author (if known)[/green]", default="unknown")
        
        prompt = f"""Analyze this literary passage:

Work: {work_info}
Passage:
{passage}

Provide:
1. 📋 OVERVIEW
   - Context in the work
   - Summary of passage

2. 🎨 LITERARY DEVICES
   - Metaphor/simile
   - Imagery
   - Symbolism
   - Irony
   - Foreshadowing
   - Others present

3. 🎭 TONE & MOOD
   - Author's tone
   - Mood created
   - How achieved

4. 📝 LANGUAGE ANALYSIS
   - Diction choices
   - Sentence structure
   - Sound devices

5. 🎯 THEMATIC SIGNIFICANCE
   - Themes present
   - How passage develops them

6. 🔗 CONNECTIONS
   - To rest of work
   - To broader literary traditions

7. 💡 INTERPRETATION
   - Deeper meanings
   - Multiple readings possible"""

    elif mode == "character-analysis":
        character = Prompt.ask("[green]Character name[/green]")
        work = Prompt.ask("[green]From which work?[/green]")
        
        prompt = f"""Analyze the character: {character}

From: {work}

Provide:
1. 👤 CHARACTER PROFILE
   - Role in story
   - Key traits
   - Background

2. 🔄 CHARACTER ARC
   - Beginning state
   - Development
   - End state

3. 💭 MOTIVATION
   - Desires and goals
   - Fears and conflicts
   - Internal vs external

4. 🔗 RELATIONSHIPS
   - Key relationships
   - How they define character

5. 📊 TECHNIQUES
   - How author reveals character
   - Direct vs indirect characterization

6. 🎭 SYMBOLISM
   - What character represents
   - Archetypal connections

7. 📚 CRITICAL PERSPECTIVES
   - Different interpretations"""

    elif mode == "theme-exploration":
        theme = Prompt.ask("[green]Theme to explore[/green]")
        work = Prompt.ask("[green]In which work(s)?[/green]")
        
        prompt = f"""Explore the theme: {theme}

In: {work}

Provide:
1. 📋 THEME STATEMENT
   - What the work says about this theme
   - Author's perspective

2. 📍 WHERE IT APPEARS
   - Key scenes/passages
   - How it's developed

3. 🎭 CHARACTERS & THEME
   - Who embodies the theme
   - Contrasting perspectives

4. 🎨 SYMBOLS & MOTIFS
   - Symbolic representations
   - Recurring images

5. 🔄 EVOLUTION
   - How theme develops
   - Resolution (if any)

6. 🌍 CONTEXT
   - Historical relevance
   - Universal significance

7. 💡 YOUR ANALYSIS
   - Interpretation
   - Significance"""

    else:  # literary-devices
        console.print("\n[yellow]Paste text to analyze for literary devices:[/yellow]")
        text = get_multiline_input("Enter text (type 'END' when done):")
        
        prompt = f"""Identify and explain literary devices:

{text}

Provide:
1. 📋 DEVICES FOUND
   For each device:
   - Name
   - Example from text (quoted)
   - Effect/purpose

2. 🎨 FIGURATIVE LANGUAGE
   - Metaphors
   - Similes
   - Personification
   - Hyperbole

3. 🎵 SOUND DEVICES
   - Alliteration
   - Assonance
   - Rhythm

4. 🏗️ STRUCTURAL DEVICES
   - Repetition
   - Parallelism
   - Contrast

5. 💡 OVERALL EFFECT
   - How devices work together
   - Cumulative impact"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📚 Literary Analysis", result, "magenta")

if __name__ == "__main__":
    run()
