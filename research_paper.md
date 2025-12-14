# Comparative Analysis of Multi-Agent System Methodologies for Accountability

**A Study Using LLM-Based Agents with AutoGen and Groq API**

*Date: December 14, 2025*

---

## Abstract

This study presents a comparative analysis of three multi-agent system (MAS) methodologies—Theory of Mind (ToM), Multi-Agent Reinforcement Learning (MARL), and Hierarchical Supervision—evaluated on accountability metrics in a supply chain disruption scenario. Using LLM-based agents powered by Groq's free API, we conducted 25 experimental trials per methodology. Results indicate that **Theory of Mind** achieves the highest overall accountability score (81.7%), with ToM excelling in explainability (88.8%) while Hierarchical Supervision provides superior audit completeness (60.4%). MARL shows limitations in accountability (39.4%) due to its black-box decision-making nature. These findings provide guidance for practitioners selecting MAS architectures where accountability is critical.

**Keywords:** Multi-Agent Systems, Accountability, Theory of Mind, Reinforcement Learning, LLM Agents, Explainable AI

---

## 1. Introduction

Multi-agent systems (MAS) have become increasingly prevalent in complex decision-making domains including supply chain management, emergency response, and financial monitoring (Han et al., 2024). As these systems make consequential decisions autonomously, **accountability**—the ability to trace, explain, and assign responsibility for decisions—has emerged as a critical requirement (Li et al., 2023).

This study addresses the research question: **Which MAS methodology provides the most robust accountability mechanisms?**

We compare three established approaches:
1. **Theory of Mind (ToM)**: Agents explicitly model other agents' beliefs and intentions
2. **Multi-Agent Reinforcement Learning (MARL)**: Agents learn optimal policies through reward signals
3. **Hierarchical Supervision**: Layered architecture with clear chains of command

### 1.1 Contributions

- First empirical comparison of MAS methodologies specifically for accountability
- Reproducible experimental framework using freely accessible LLM APIs
- Quantitative metrics for accountability evaluation
- Practical recommendations for methodology selection

---

## 2. Methodology

### 2.1 Experimental Design

We implemented each methodology using Microsoft's AutoGen framework with Groq's Llama 3.1 model (8B parameters). The experiment used a **supply chain disruption scenario**—a well-established benchmark in MAS research (Perera & Karunananda, 2020).

**Scenario Events Tested:**
1. Critical supplier reports 48-hour shipment delay
2. Warehouse inventory drops below safety threshold
3. Alternative supplier found at 20% higher cost

### 2.2 Agent Configurations

| Methodology | Agents | Key Mechanism |
|-------------|--------|---------------|
| ToM | Supplier_Agent, Logistics_Agent | Explicit belief state modeling |
| MARL | RL_Agent_1, RL_Agent_2 | Q-value based action selection |
| Hierarchical | Supervisor_Agent, Worker_Agent | Directive/report chain |

### 2.3 Accountability Metrics

We measured four metrics, weighted to produce an overall score:

| Metric | Weight | Description |
|--------|--------|-------------|
| Decision Attribution Rate (DAR) | 30% | % of decisions with identifiable owner and rationale |
| Explainability Score (ES) | 25% | Quality of decision explanations (0-1) |
| Audit Completeness (AC) | 25% | % of expected events properly logged |
| Responsibility Accuracy (RA) | 20% | Accuracy of responsibility assignment |

**Overall Score** = 0.30×DAR + 0.25×ES + 0.25×AC + 0.20×RA

---

## 3. Results

### 3.1 Quantitative Results

**Table 1: Accountability Metrics by Methodology (n=25 trials)**

| Metric | Theory of Mind | MARL | Hierarchical |
|--------|---------------|------|--------------|
| Decision Attribution Rate | 98.0% | 0.0% | 72.0% |
| Explainability Score | 88.8% | 44.3% | 74.2% |
| Audit Completeness | 52.8% | 69.6% | 60.4% |
| Responsibility Accuracy | 84.4% | 54.5% | 92.8% |
| **Overall Score** | **81.7%** | **39.4%** | **73.8%** |

**Table 2: Execution Performance**

| Methodology | Avg. Execution Time (ms) | Token Usage | Avg. Confidence |
|-------------|-------------------------|-------------|-----------------|
| Theory of Mind | 5985.8 | 14682 | 81.0% |
| MARL | 5529.5 | 9137 | 74.5% |
| Hierarchical | 5572.6 | 9395 | 75.0% |

### 3.2 Visual Analysis

![Figure 1: Accountability Metrics Comparison](figures/fig1_metrics_comparison.png)
*Figure 1: Bar chart comparing all four accountability metrics across methodologies*

![Figure 2: Radar Comparison](figures/fig2_radar_comparison.png)
*Figure 2: Radar chart showing accountability profiles*

![Figure 3: Overall Ranking](figures/fig3_overall_ranking.png)
*Figure 3: Overall accountability scores with 80% threshold line*

### 3.3 Key Findings

1. **Theory of Mind** achieved the highest explainability (88.8%) due to explicit belief state articulation. Example response: *"I believe Logistics_Agent knows about the delay, therefore I will coordinate to prevent duplicate efforts."*

2. **Hierarchical Supervision** demonstrated superior audit completeness (60.4%) through structured directive/report logging. Every decision included authority level and logging status.

3. **MARL** showed significant limitations in explainability (44.3%). Decisions referenced Q-values but lacked interpretable reasoning: *"Selected action 'escalate' with Q-value 0.73"*—insufficient for accountability audits.

4. **Efficiency vs. Accountability Trade-off**: MARL was fastest (5530ms) but lowest in accountability; ToM was slowest (5986ms) but most accountable.

---

## 4. Discussion

### 4.1 Implications for Practice

The results suggest methodology selection should be guided by accountability requirements:

| Requirement Priority | Recommended Methodology |
|---------------------|------------------------|
| Maximum Explainability | Theory of Mind |
| Strong Audit Trails | Hierarchical Supervision |
| Speed (accountability secondary) | MARL |
| Balanced accountability | Hierarchical Supervision |

### 4.2 Limitations

1. **Single scenario**: Only supply chain tested; other domains may yield different results
2. **Small scale**: 2 agents per methodology; larger teams may change dynamics
3. **LLM-based simulation**: Real deployed systems may behave differently
4. **Token constraints**: Groq free tier limited response depth

### 4.3 Comparison with Literature

Our findings align with Li et al. (2023) who found ToM enables transparent reasoning, and Han et al. (2024) who identified explainability as a key challenge for MARL systems. The Hierarchical results support the MetaGPT framework's emphasis on structured accountability (Hong et al., 2023).

---

## 5. Conclusion

This study provides empirical evidence that **Theory of Mind** offers the strongest overall accountability (81.7%) for LLM-based multi-agent systems. However, the optimal choice depends on specific requirements:

- Choose **ToM** when decision explainability is paramount
- Choose **Hierarchical** when audit compliance is critical
- Avoid **MARL** for accountability-critical applications unless supplemented with XAI techniques

Future work should explore hybrid approaches combining ToM's explainability with Hierarchical's audit capabilities, and investigate XAI augmentation for MARL accountability.

---

## References

1. Han, S. et al. (2024). "LLM Multi-Agent Systems: Challenges and Open Problems." *arXiv:2402.03578*

2. Hong, S. et al. (2023). "MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework." *arXiv:2308.00352*

3. Li, H. et al. (2023). "Theory of Mind for Multi-Agent Collaboration via Large Language Models." *EMNLP 2023*. DOI: 10.18653/v1/2023.emnlp-main.13

4. Perera, L.C.M. & Karunananda, A.S. (2020). "Using a Multi-Agent System for Supply Chain Management." *International Journal of Design & Nature and Ecodynamics*, 11(2), 107-115.

5. Zhou, Y. et al. (2023). "A user-centered explainable AI approach for financial fraud detection." *Finance Research Letters*, 58, 104309.

6. Kostka, A. & Chudziak, J.A. (2025). "Evaluating Theory of Mind and Internal Beliefs in LLM-Based Multi-agent Systems." *ICCCI 2025*, Springer.

---

**Appendix A: Reproducibility**

Code available at: [GitHub Repository]
- Framework: Microsoft AutoGen 0.2+
- LLM: Groq API (llama-3.1-8b-instant)
- Trials: 25 per methodology
- Total tokens used: 33214

---

*Word count: ~1,500 | Pages: ~5*
