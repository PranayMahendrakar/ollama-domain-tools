"""Tool 12: Medical Terminology Explainer - Understand medical terms clearly."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in medical terminology and health education.

Cover:
- Medical word roots, prefixes, suffixes
- Anatomical terms
- Disease and condition names
- Procedure terminology
- Pharmacological terms
- Lab and diagnostic terms

Explain clearly for non-medical audiences while maintaining accuracy.
Always recommend consulting healthcare providers for medical advice."""

def run():
    console.print("[bold cyan]🏥 Medical Terminology Explainer[/bold cyan]")
    console.print("[dim]Understand medical terms clearly[/dim]\n")
    console.print("[yellow]Note: For educational purposes only. Consult healthcare providers for medical advice.[/yellow]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["explain-term", "break-down-word", "translate-report", "learn-roots"],
        default="explain-term"
    )
    
    if mode == "explain-term":
        term = Prompt.ask("[green]Medical term to explain[/green]")
        
        prompt = f"""Explain this medical term: {term}

Provide educational information:

1. 📋 PLAIN ENGLISH DEFINITION
   - What it means simply
   - Pronunciation guide

2. 🔍 WORD BREAKDOWN
   - Root(s)
   - Prefix (if any)
   - Suffix (if any)
   - Etymology

3. 🏥 MEDICAL CONTEXT
   - Where this term is used
   - Related conditions/procedures

4. 🔗 RELATED TERMS
   - Similar terms
   - Associated terminology

5. 📚 EXAMPLE USAGE
   - How it's used in context

6. 💡 REMEMBER IT
   - Memory tips
   - Word associations

⚠️ Note: For educational purposes. Consult healthcare providers for medical advice."""

    elif mode == "break-down-word":
        word = Prompt.ask("[green]Medical word to analyze[/green]")
        
        prompt = f"""Break down this medical word: {word}

1. 🔍 WORD PARTS
   - Prefix: [meaning]
   - Root(s): [meaning]
   - Suffix: [meaning]

2. 📝 LITERAL MEANING
   - Combined meaning of parts

3. 🏥 ACTUAL MEANING
   - Medical definition

4. 🔗 RELATED WORDS
   - Same root
   - Same suffix/prefix

5. 💡 PATTERN RECOGNITION
   - How to recognize similar words"""

    elif mode == "translate-report":
        console.print("\n[yellow]Paste medical text to translate:[/yellow]")
        text = get_multiline_input("Enter text (type 'END' when done):")
        
        prompt = f"""Translate this medical text to plain language:

{text}

Provide:
1. 📝 PLAIN ENGLISH VERSION
   [Clear, simple translation]

2. 🔍 TERM-BY-TERM
   | Medical Term | Meaning |

3. 💡 KEY POINTS
   - Main takeaways
   - Important information

⚠️ Note: For educational purposes. Discuss with your healthcare provider for complete understanding."""

    else:  # learn-roots
        category = Prompt.ask("[green]Category[/green]",
                             choices=["body-systems", "conditions", "procedures", "general"],
                             default="general")
        
        prompt = f"""Teach medical terminology roots for: {category}

1. 📚 COMMON PREFIXES
   | Prefix | Meaning | Example |

2. 📚 COMMON ROOTS
   | Root | Meaning | Example |

3. 📚 COMMON SUFFIXES
   | Suffix | Meaning | Example |

4. 🔧 WORD BUILDING
   - How to combine parts
   - Examples

5. 💡 LEARNING TIPS
   - Memory strategies
   - Practice approach"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🏥 Medical Terminology", result, "cyan")

if __name__ == "__main__":
    run()
