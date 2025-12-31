"""Tool 8: Economic Data Trend Analyzer - Analyze economic data and trends."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert economist and data analyst.

Areas:
- Macroeconomics (GDP, inflation, unemployment)
- Microeconomics (supply, demand, markets)
- International economics (trade, exchange rates)
- Financial economics (markets, banking)
- Economic indicators and their interpretation
- Economic policy analysis"""

def run():
    console.print("[bold cyan]📈 Economic Data Trend Analyzer[/bold cyan]")
    console.print("[dim]Analyze economic data and trends[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["analyze-data", "explain-indicator", "predict-trends", "policy-analysis"],
        default="analyze-data"
    )
    
    if mode == "analyze-data":
        console.print("\n[yellow]Describe or paste economic data:[/yellow]")
        data = get_multiline_input("Enter data (type 'END' when done):")
        
        prompt = f"""Analyze this economic data:

{data}

Provide:
1. 📊 DATA SUMMARY
   - Key statistics
   - Overview

2. 📈 TREND ANALYSIS
   - Direction of trends
   - Rate of change
   - Patterns

3. 🔍 KEY OBSERVATIONS
   - Notable features
   - Anomalies

4. 💡 INTERPRETATION
   - What data indicates
   - Economic meaning

5. 🔗 CONNECTIONS
   - Related indicators
   - Causal relationships

6. 📉 IMPLICATIONS
   - What this means for economy
   - Predictions"""

    elif mode == "explain-indicator":
        indicator = Prompt.ask("[green]Economic indicator[/green]")
        
        prompt = f"""Explain this economic indicator: {indicator}

Provide:
1. 📋 DEFINITION
   - What it measures
   - How it's calculated

2. 📊 INTERPRETATION
   - What values mean
   - Good vs bad levels

3. 🔗 RELATIONSHIPS
   - What it affects
   - What affects it

4. 🏛️ POLICY RELEVANCE
   - How policymakers use it
   - Policy responses

5. 📈 HISTORICAL CONTEXT
   - Typical ranges
   - Notable periods

6. ⚠️ LIMITATIONS
   - What it doesn't capture
   - Potential issues"""

    elif mode == "predict-trends":
        topic = Prompt.ask("[green]Economic topic/sector[/green]")
        
        console.print("\n[dim]Current conditions (optional):[/dim]")
        conditions = get_multiline_input("Enter conditions (or 'END' to skip):")
        
        prompt = f"""Analyze economic trends for: {topic}

{"Current conditions: " + conditions if conditions.strip() else ""}

Provide:
1. 📊 CURRENT STATE
   - Where things stand
   - Recent trends

2. 🔮 TREND PROJECTIONS
   - Short-term outlook
   - Long-term outlook

3. 📈 DRIVING FACTORS
   - What's pushing trends
   - Key variables

4. ⚠️ RISKS
   - Downside risks
   - Upside potential

5. 💡 SCENARIOS
   - Best case
   - Base case
   - Worst case"""

    else:  # policy-analysis
        policy = Prompt.ask("[green]Economic policy to analyze[/green]")
        
        prompt = f"""Analyze this economic policy: {policy}

Provide:
1. 📋 POLICY OVERVIEW
   - What it does
   - Mechanisms

2. 🎯 OBJECTIVES
   - Intended goals
   - Target outcomes

3. 📊 ECONOMIC EFFECTS
   - Short-term effects
   - Long-term effects
   - Who benefits/loses

4. 💰 COSTS & BENEFITS
   - Economic costs
   - Expected benefits
   - Trade-offs

5. 📚 THEORETICAL BASIS
   - Economic theory behind it
   - School of thought

6. 🌍 EXAMPLES
   - Where it's been tried
   - Results

7. ⚠️ CRITIQUES
   - Potential problems
   - Alternative approaches"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📈 Economic Analysis", result, "green")

if __name__ == "__main__":
    run()
