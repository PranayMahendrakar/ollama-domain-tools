"""Tool 13: Environmental Impact Assessment Tool - Analyze environmental impacts."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert environmental scientist.

Areas:
- Ecological impact assessment
- Climate change effects
- Pollution and contamination
- Biodiversity impacts
- Resource depletion
- Sustainability analysis
- Environmental regulations
- Mitigation strategies"""

def run():
    console.print("[bold cyan]🌍 Environmental Impact Assessment Tool[/bold cyan]")
    console.print("[dim]Analyze environmental impacts and sustainability[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["assess-impact", "analyze-issue", "mitigation-strategies", "compare-options"],
        default="assess-impact"
    )
    
    if mode == "assess-impact":
        console.print("\n[yellow]Describe the project or activity:[/yellow]")
        project = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Assess environmental impact:

Project/Activity:
{project}

Provide:
1. 📊 IMPACT SUMMARY
   - Overall impact level
   - Key concerns

2. 🌍 ENVIRONMENTAL FACTORS
   
   Air Quality:
   - Potential impacts
   - Severity rating
   
   Water Resources:
   - Potential impacts
   - Severity rating
   
   Land/Soil:
   - Potential impacts
   - Severity rating
   
   Biodiversity:
   - Potential impacts
   - Severity rating
   
   Climate:
   - Carbon footprint
   - GHG emissions

3. 👥 SOCIAL IMPACTS
   - Community effects
   - Health considerations

4. ⏱️ TEMPORAL SCALE
   - Short-term impacts
   - Long-term impacts

5. 🔧 MITIGATION MEASURES
   - Recommendations
   - Best practices

6. 📋 MONITORING NEEDS
   - What to track
   - Indicators"""

    elif mode == "analyze-issue":
        issue = Prompt.ask("[green]Environmental issue[/green]")
        
        prompt = f"""Analyze this environmental issue: {issue}

Provide:
1. 📋 ISSUE OVERVIEW
   - What it is
   - Scale and scope

2. 🔬 CAUSES
   - Primary drivers
   - Contributing factors

3. 📊 IMPACTS
   - Ecological effects
   - Human effects
   - Economic effects

4. 🌍 GEOGRAPHIC SCOPE
   - Where it's happening
   - Hotspots

5. 📈 TRENDS
   - Current trajectory
   - Projections

6. 🔧 SOLUTIONS
   - Current approaches
   - Promising strategies

7. 🏛️ POLICY CONTEXT
   - Regulations
   - International agreements"""

    elif mode == "mitigation-strategies":
        impact = Prompt.ask("[green]Environmental impact to mitigate[/green]")
        
        console.print("\n[dim]Context (optional):[/dim]")
        context = get_multiline_input("Enter context (or 'END' to skip):")
        
        prompt = f"""Develop mitigation strategies for: {impact}

{"Context: " + context if context.strip() else ""}

Provide:
1. 🎯 MITIGATION GOALS
   - What to achieve
   - Targets

2. 🔧 STRATEGIES
   For each strategy:
   - Description
   - Effectiveness
   - Cost
   - Implementation

3. 📊 PRIORITIZATION
   - High priority actions
   - Quick wins
   - Long-term measures

4. 💰 COST-BENEFIT
   - Economic analysis
   - ROI of measures

5. ✅ IMPLEMENTATION PLAN
   - Steps
   - Timeline

6. 📈 MONITORING
   - Success metrics
   - Evaluation"""

    else:  # compare-options
        console.print("\n[yellow]Describe the options to compare:[/yellow]")
        options = get_multiline_input("Enter options (type 'END' when done):")
        
        prompt = f"""Compare environmental options:

{options}

Provide:
1. 📊 COMPARISON MATRIX
   | Criteria | Option 1 | Option 2 | ... |
   - Carbon footprint
   - Water use
   - Land use
   - Biodiversity
   - Pollution
   - Cost

2. 🌍 ENVIRONMENTAL RANKING
   - Best to worst
   - Rationale

3. ⚖️ TRADE-OFFS
   - What each sacrifices
   - What each gains

4. 💡 RECOMMENDATION
   - Best overall option
   - Context-dependent choices"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🌍 Environmental Assessment", result, "green")

if __name__ == "__main__":
    run()
