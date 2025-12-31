"""Tool 5: Biological Classification Helper - Understand taxonomy and classification."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert biologist specializing in taxonomy and classification.

Classification levels:
- Domain, Kingdom, Phylum, Class, Order, Family, Genus, Species

Cover:
- Linnean taxonomy
- Phylogenetics and cladistics
- Evolutionary relationships
- Dichotomous keys
- Naming conventions
- Major groups of organisms"""

def run():
    console.print("[bold cyan]🦋 Biological Classification Helper[/bold cyan]")
    console.print("[dim]Understand taxonomy and classification[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["classify-organism", "explain-group", "compare-species", "create-key"],
        default="classify-organism"
    )
    
    if mode == "classify-organism":
        organism = Prompt.ask("[green]Organism name (common or scientific)[/green]")
        
        prompt = f"""Classify this organism: {organism}

Provide:
1. 🔬 FULL CLASSIFICATION
   - Domain:
   - Kingdom:
   - Phylum:
   - Class:
   - Order:
   - Family:
   - Genus:
   - Species:
   - Scientific name:

2. 📋 KEY CHARACTERISTICS
   - Defining features at each level
   - What makes it belong to each group

3. 🔗 EVOLUTIONARY CONTEXT
   - Related organisms
   - Evolutionary history

4. 🌍 ECOLOGY
   - Habitat
   - Role in ecosystem
   - Distribution

5. 🧬 UNIQUE FEATURES
   - Distinctive characteristics
   - Adaptations

6. 💡 INTERESTING FACTS
   - Notable information"""

    elif mode == "explain-group":
        group = Prompt.ask("[green]Taxonomic group to explain[/green]")
        level = Prompt.ask("[green]Level[/green]",
                          choices=["domain", "kingdom", "phylum", "class", "order", "family", "genus"],
                          default="phylum")
        
        prompt = f"""Explain the taxonomic group: {group}

Level: {level}

Provide:
1. 📋 GROUP OVERVIEW
   - Definition
   - Number of species
   - Major subgroups

2. 🔬 DEFINING CHARACTERISTICS
   - Synapomorphies (shared derived traits)
   - Key features

3. 📊 DIVERSITY
   - Major representatives
   - Range of forms

4. 🌍 DISTRIBUTION
   - Where found
   - Habitats

5. 🔄 EVOLUTION
   - Origin
   - Evolutionary history

6. 🔗 RELATIONSHIPS
   - Related groups
   - Phylogenetic position"""

    elif mode == "compare-species":
        species1 = Prompt.ask("[green]First species[/green]")
        species2 = Prompt.ask("[green]Second species[/green]")
        
        prompt = f"""Compare these species:

Species 1: {species1}
Species 2: {species2}

Provide:
1. 📊 CLASSIFICATION COMPARISON
   | Level | {species1} | {species2} |

2. 🔬 PHYSICAL DIFFERENCES
   - Morphology
   - Size
   - Coloration

3. 🌍 ECOLOGICAL DIFFERENCES
   - Habitat
   - Diet
   - Behavior

4. 🔗 EVOLUTIONARY RELATIONSHIP
   - Common ancestor
   - Divergence

5. 🧬 GENETIC SIMILARITY
   - How closely related

6. 💡 KEY DISTINCTIONS
   - How to tell them apart"""

    else:  # create-key
        organisms = Prompt.ask("[green]Organisms to include (comma-separated)[/green]")
        
        prompt = f"""Create a dichotomous key for: {organisms}

Provide:
1. 🔑 DICHOTOMOUS KEY
   1a. [characteristic] → go to 2
   1b. [alternative] → go to 3
   ...
   (Complete functional key)

2. 📋 KEY FEATURES USED
   - Observable characteristics
   - Why each was chosen

3. 💡 HOW TO USE
   - Instructions
   - Tips for identification

4. ⚠️ POTENTIAL CONFUSION
   - Similar species
   - How to distinguish"""

    console.print("\n[yellow]Classifying...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🦋 Classification", result, "green")

if __name__ == "__main__":
    run()
