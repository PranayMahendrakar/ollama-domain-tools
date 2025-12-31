# 🔬 Ollama Domain-Specific Tools

**15 AI-Powered Subject Matter Experts**

A collection of local LLM-powered tools built with [Ollama](https://ollama.ai) covering various academic disciplines and specialized knowledge domains.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Ollama](https://img.shields.io/badge/Ollama-Required-orange.svg)

## 📋 Tools Included

| # | Tool | Description |
|---|------|-------------|
| 1 | **Chemistry Formula Explainer** | Understand formulas, balance equations, reactions |
| 2 | **Physics Problem Walkthrough** | Step-by-step physics problem solving |
| 3 | **Historical Document Context** | Analyze documents in historical context |
| 4 | **Literary Analysis Assistant** | Deep literary analysis and interpretation |
| 5 | **Biological Classification Helper** | Taxonomy and organism classification |
| 6 | **Geography Interpreter** | Geographic data and pattern analysis |
| 7 | **Psychology Concept Clarifier** | Understand psychological concepts |
| 8 | **Economic Data Trend Analyzer** | Analyze economic data and trends |
| 9 | **Mathematical Proof Guide** | Learn and construct mathematical proofs |
| 10 | **Political Science Summarizer** | Understand political debates objectively |
| 11 | **Art History Style Identifier** | Identify and understand art movements |
| 12 | **Medical Terminology Explainer** | Understand medical terms clearly |
| 13 | **Environmental Impact Tool** | Assess environmental impacts |
| 14 | **Cultural Artifact Analysis** | Analyze material culture and artifacts |
| 15 | **Engineering Design Coach** | Master engineering design principles |

## 🚀 Quick Start

### Prerequisites

1. **Install Ollama** (https://ollama.ai)
   ```bash
   curl -fsSL https://ollama.ai/install.sh | sh
   ```

2. **Pull a model**
   ```bash
   ollama pull llama3.2
   ```

3. **Start Ollama**
   ```bash
   ollama serve
   ```

### Installation

```bash
cd ollama-domain-tools
pip install -r requirements.txt
python main.py
```

## 📖 Tool Details

### 1. Chemistry Formula Explainer
- Formula breakdown and structure
- Equation balancing with steps
- Reaction type classification
- IUPAC nomenclature

### 2. Physics Problem Walkthrough
- Step-by-step problem solving
- Concept explanations
- Equation derivations
- Practice problem generation

### 3. Historical Document Context
- Primary source analysis
- Historical context provision
- Source comparison
- Timeline creation

### 4. Literary Analysis Assistant
- Passage analysis
- Character analysis
- Theme exploration
- Literary device identification

### 5. Biological Classification Helper
- Full taxonomic classification
- Group explanations
- Species comparison
- Dichotomous key creation

### 6. Geography Interpreter
- Regional analysis
- Geographic phenomena
- Map interpretation
- Place comparison

### 7. Psychology Concept Clarifier
- Concept explanations
- Behavior analysis
- Research method explanation
- Theory application

### 8. Economic Data Trend Analyzer
- Data analysis
- Indicator explanation
- Trend prediction
- Policy analysis

### 9. Mathematical Proof Guide
- Proof construction
- Technique learning
- Proof verification
- Proof explanation

### 10. Political Science Summarizer
- Balanced debate summaries
- Ideology explanations
- Policy analysis
- System comparison

### 11. Art History Style Identifier
- Style identification
- Movement explanation
- Artwork analysis
- Style comparison

### 12. Medical Terminology Explainer
- Term definitions
- Word breakdown
- Report translation
- Root learning

### 13. Environmental Impact Tool
- Impact assessment
- Issue analysis
- Mitigation strategies
- Option comparison

### 14. Cultural Artifact Analysis
- Artifact analysis
- Cultural context
- Artifact comparison
- Origin identification

### 15. Engineering Design Coach
- Principle explanation
- Design review
- Problem solving
- Approach comparison

## 📁 Project Structure

```
ollama-domain-tools/
├── main.py                      # Main menu
├── requirements.txt             # Dependencies
├── README.md                    # This file
└── tools/
    ├── __init__.py
    ├── base.py                  # Shared utilities
    ├── chemistry_explainer.py   # Tool 1
    ├── physics_walkthrough.py   # Tool 2
    ├── history_context.py       # Tool 3
    ├── literary_analysis.py     # Tool 4
    ├── bio_classification.py    # Tool 5
    ├── geography_interpreter.py # Tool 6
    ├── psychology_clarifier.py  # Tool 7
    ├── economics_analyzer.py    # Tool 8
    ├── math_proofs.py           # Tool 9
    ├── polisci_summarizer.py    # Tool 10
    ├── art_history.py           # Tool 11
    ├── medical_terms.py         # Tool 12
    ├── environmental_impact.py  # Tool 13
    ├── artifact_analysis.py     # Tool 14
    └── engineering_coach.py     # Tool 15
```

## ⚙️ Configuration

Change the default model in `tools/base.py`:
```python
DEFAULT_MODEL = "llama3.2"
```

## 📝 License

MIT License - Free to use and modify!

---

**Keep Exploring! 🔬**
