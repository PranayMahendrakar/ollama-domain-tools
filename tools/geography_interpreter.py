"""Tool 6: Geographical Information Interpreter - Understand geographic data and patterns."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert geographer covering physical and human geography.

Topics:
- Physical geography (landforms, climate, ecosystems)
- Human geography (population, culture, economics)
- Cartography and GIS
- Spatial analysis
- Regional geography
- Environmental geography"""

def run():
    console.print("[bold cyan]🗺️ Geographical Information Interpreter[/bold cyan]")
    console.print("[dim]Understand geographic data and patterns[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["analyze-region", "explain-phenomenon", "interpret-map", "compare-places"],
        default="analyze-region"
    )
    
    if mode == "analyze-region":
        region = Prompt.ask("[green]Region to analyze[/green]")
        
        prompt = f"""Analyze the geography of: {region}

Provide:
1. 📍 LOCATION
   - Absolute location (coordinates)
   - Relative location
   - Boundaries

2. 🏔️ PHYSICAL GEOGRAPHY
   - Landforms
   - Climate
   - Water features
   - Natural resources

3. 👥 HUMAN GEOGRAPHY
   - Population
   - Culture
   - Economy
   - Urban areas

4. 🌍 REGIONAL CONTEXT
   - Neighboring regions
   - Regional role

5. 🔄 CHANGES
   - Historical changes
   - Current trends

6. 💡 SIGNIFICANCE
   - Why this region matters"""

    elif mode == "explain-phenomenon":
        phenomenon = Prompt.ask("[green]Geographic phenomenon[/green]")
        
        prompt = f"""Explain this geographic phenomenon: {phenomenon}

Provide:
1. 📋 DEFINITION
   - What it is
   - Types/variations

2. 🔬 CAUSES
   - Physical processes
   - Human factors (if applicable)

3. 🌍 WHERE IT OCCURS
   - Geographic distribution
   - Examples

4. 📊 EFFECTS
   - Environmental impacts
   - Human impacts

5. 🔗 RELATED PHENOMENA
   - Connections
   - Similar processes

6. 💡 CASE STUDY
   - Specific example in detail"""

    elif mode == "interpret-map":
        console.print("\n[yellow]Describe the map or data:[/yellow]")
        map_desc = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Interpret this geographic information:

{map_desc}

Provide:
1. 📊 DATA INTERPRETATION
   - What the data shows
   - Patterns visible

2. 🗺️ SPATIAL ANALYSIS
   - Distribution patterns
   - Clusters and gaps
   - Correlations

3. 🔍 KEY FEATURES
   - Notable observations
   - Outliers

4. 💡 EXPLANATIONS
   - Why these patterns exist
   - Contributing factors

5. 📈 TRENDS
   - What changes might occur
   - Predictions"""

    else:  # compare-places
        place1 = Prompt.ask("[green]First place[/green]")
        place2 = Prompt.ask("[green]Second place[/green]")
        
        prompt = f"""Compare: {place1} and {place2}

Provide:
1. 📊 COMPARISON TABLE
   | Aspect | {place1} | {place2} |
   - Location
   - Climate
   - Population
   - Economy
   - Culture

2. 🏔️ PHYSICAL SIMILARITIES/DIFFERENCES
   - Landforms
   - Climate
   - Environment

3. 👥 HUMAN SIMILARITIES/DIFFERENCES
   - Demographics
   - Economy
   - Culture

4. 🔗 CONNECTIONS
   - Relationships between them
   - Trade/migration

5. 💡 INSIGHTS
   - Key takeaways"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🗺️ Geographic Analysis", result, "cyan")

if __name__ == "__main__":
    run()
