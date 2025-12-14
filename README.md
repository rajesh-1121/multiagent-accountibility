# Multi-Agent System Accountability Research

A comparative analysis of three Multi-Agent System (MAS) methodologies for accountability using LLM-based agents.

## 📊 Research Overview

This study compares **Theory of Mind (ToM)**, **Multi-Agent Reinforcement Learning (MARL)**, and **Hierarchical Supervision** on accountability metrics in a supply chain disruption scenario.

### Key Findings (25 Trials per Methodology)

| Methodology | Decision Attribution | Explainability | Audit Completeness | Responsibility | **Overall Score** |
|-------------|---------------------|----------------|--------------------|--------------------|-------------------|
| **Theory of Mind** | 98.0% | 88.8% | 52.8% | 84.4% | **81.7%** 🏆 |
| **Hierarchical** | 72.0% | 74.2% | 60.4% | 92.8% | **73.8%** |
| **MARL** | 0.0% | 44.3% | 69.6% | 54.5% | **39.4%** |

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Groq API key (free tier works)

### Installation

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install groq matplotlib streamlit
```

### Set API Key

```bash
export GROQ_API_KEY="your-groq-api-key"
```

### Run Experiment

```bash
# Run the experiment (25 trials per methodology)
python run_experiment.py

# Generate research paper and figures
python generate_paper.py

# Launch interactive dashboard
streamlit run app.py
```

## 📁 Project Structure

```
mini_research/
├── run_experiment.py          # Main experiment runner
├── generate_paper.py          # Paper and figure generator
├── app.py                     # Streamlit dashboard
├── experiment_results.json    # Raw experimental data
├── research_paper.md          # Complete research paper
├── EVALUATION_METHODOLOGY.md  # Detailed evaluation methodology
├── requirements.txt           # Python dependencies
└── figures/
    ├── fig1_metrics_comparison.png
    ├── fig2_radar_comparison.png
    └── fig3_overall_ranking.png
```

## 📖 Methodology

### Three Approaches Compared

1. **Theory of Mind (ToM)**: Agents explicitly model other agents' beliefs and intentions
2. **Multi-Agent Reinforcement Learning (MARL)**: Agents learn optimal policies through reward signals
3. **Hierarchical Supervision**: Layered architecture with clear chains of command

### Accountability Metrics

| Metric | Weight | Description |
|--------|--------|-------------|
| Decision Attribution Rate (DAR) | 30% | % of decisions with identifiable owner and rationale |
| Explainability Score (ES) | 25% | Quality of decision explanations |
| Audit Completeness (AC) | 25% | % of expected events properly logged |
| Responsibility Accuracy (RA) | 20% | Accuracy of responsibility assignment |

**Overall Score** = 0.30×DAR + 0.25×ES + 0.25×AC + 0.20×RA

## 📈 Experiment Stats

- **Total Trials**: 75 (25 per methodology)
- **Total Tokens**: 33,214
- **LLM Model**: llama-3.1-8b-instant (Groq API)
- **Scenario**: Supply chain disruption

## 💡 Recommendations

- **Choose ToM** when decision explainability is paramount
- **Choose Hierarchical** when audit compliance is critical
- **Avoid MARL** for accountability-critical applications unless supplemented with XAI techniques

## 📚 References

1. Han, S. et al. (2024). "LLM Multi-Agent Systems: Challenges and Open Problems." *arXiv:2402.03578*
2. Hong, S. et al. (2023). "MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework." *arXiv:2308.00352*
3. Li, H. et al. (2023). "Theory of Mind for Multi-Agent Collaboration via Large Language Models." *EMNLP 2023*

## 📝 License

MIT License

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
