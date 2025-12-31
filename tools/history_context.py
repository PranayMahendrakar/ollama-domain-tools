"""Tool 3: Historical Document Context Provider - Understand historical documents in context."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert historian specializing in primary source analysis.

Analysis framework:
- Historical context (time, place, circumstances)
- Author/creator background
- Purpose and audience
- Bias and perspective
- Significance and impact
- Connections to broader themes

Cover all major historical periods and regions."""

def run():
    console.print("[bold cyan]📜 Historical Document Context Provider[/bold cyan]")
    console.print("[dim]Understand historical documents in context[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["analyze-document", "provide-context", "compare-sources", "timeline"],
        default="analyze-document"
    )
    
    if mode == "analyze-document":
        console.print("\n[yellow]Paste the historical document or describe it:[/yellow]")
        document = get_multiline_input("Enter document (type 'END' when done):")
        
        doc_type = Prompt.ask("[green]Document type[/green]",
                             choices=["letter", "speech", "treaty", "law", "newspaper", 
                                     "diary", "official-record", "other"],
                             default="other")
        
        prompt = f"""Analyze this historical document:

Type: {doc_type}
Document:
{document}

Provide:
1. 📋 BASIC INFORMATION
   - Likely date/period
   - Author (if identifiable)
   - Type of document

2. 🌍 HISTORICAL CONTEXT
   - What was happening at this time
   - Relevant events and conditions
   - Social/political climate

3. 👤 AUTHOR ANALYSIS
   - Who created this
   - Their background and position
   - Their motivations

4. 🎯 PURPOSE & AUDIENCE
   - Why was this created
   - Who was the intended audience
   - What response was sought

5. 📊 BIAS & PERSPECTIVE
   - Point of view represented
   - What's emphasized/omitted
   - Limitations as a source

6. 💡 SIGNIFICANCE
   - Historical importance
   - Impact at the time
   - Legacy

7. 🔗 CONNECTIONS
   - Related documents
   - Broader historical themes"""

    elif mode == "provide-context":
        event = Prompt.ask("[green]Historical event or period[/green]")
        
        prompt = f"""Provide historical context for: {event}

1. 📅 TIMELINE
   - Key dates
   - Preceding events
   - Following events

2. 🌍 SETTING
   - Geographic scope
   - Political situation
   - Social conditions
   - Economic factors

3. 👥 KEY FIGURES
   - Major players
   - Their roles and motivations

4. 🔄 CAUSES
   - Long-term causes
   - Immediate triggers

5. 📊 EFFECTS
   - Short-term outcomes
   - Long-term consequences

6. 📚 PRIMARY SOURCES
   - Key documents from this period
   - What they reveal

7. 🎓 HISTORIOGRAPHY
   - How historians have interpreted this
   - Debates and perspectives"""

    elif mode == "compare-sources":
        console.print("\n[yellow]Describe the sources to compare:[/yellow]")
        sources = get_multiline_input("Enter sources (type 'END' when done):")
        
        prompt = f"""Compare these historical sources:

{sources}

Provide:
1. 📊 COMPARISON TABLE
   | Aspect | Source 1 | Source 2 |
   - Date
   - Author
   - Perspective
   - Purpose

2. 🔍 POINTS OF AGREEMENT
   - What they confirm together

3. ⚡ POINTS OF CONFLICT
   - Where they disagree
   - Why they might differ

4. 📈 RELIABILITY ASSESSMENT
   - Strengths of each
   - Limitations of each

5. 💡 SYNTHESIS
   - What we can conclude
   - What remains uncertain"""

    else:  # timeline
        topic = Prompt.ask("[green]Topic for timeline[/green]")
        
        prompt = f"""Create historical timeline for: {topic}

1. 📅 DETAILED TIMELINE
   [Date]: [Event] - [Significance]
   
   (Include 10-15 key events)

2. 🔄 PHASES/PERIODS
   - Major phases identified
   - Characteristics of each

3. 🔗 CONNECTIONS
   - How events relate
   - Cause and effect chains

4. 💡 TURNING POINTS
   - Most significant moments
   - Why they mattered"""

    console.print("\n[yellow]Researching...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📜 Historical Context", result, "yellow")

if __name__ == "__main__":
    run()
