"""
Mini Research Dashboard - Streamlit App
Updated with 25-trial experimental results
Run: streamlit run app.py
"""
import streamlit as st
import json
import os

st.set_page_config(page_title="MAS Accountability Study", layout="wide")

# Load actual results if available, otherwise use defaults
def load_results():
    if os.path.exists("experiment_results.json"):
        with open("experiment_results.json", "r") as f:
            data = json.load(f)
            results = data["results"]
            
            # Calculate overall scores
            for key in results:
                m = results[key]["metrics"]
                results[key]["overall"] = (
                    m["decision_attribution_rate"] * 0.30 +
                    m["explainability_score"] * 0.25 +
                    m["audit_completeness"] * 0.25 +
                    m["responsibility_accuracy"] * 0.20
                )
            
            return results, data.get("total_tokens", 0)
    
    # Fallback to default results
    return {
        "tom": {
            "metrics": {
                "decision_attribution_rate": 0.98,
                "explainability_score": 0.888,
                "audit_completeness": 0.528,
                "responsibility_accuracy": 0.844,
                "avg_confidence": 0.81
            },
            "overall": 0.817,
            "avg_execution_time_ms": 5985.8,
            "total_tokens": 14682,
            "num_trials": 25
        },
        "marl": {
            "metrics": {
                "decision_attribution_rate": 0.0,
                "explainability_score": 0.443,
                "audit_completeness": 0.696,
                "responsibility_accuracy": 0.545,
                "avg_confidence": 0.745
            },
            "overall": 0.394,
            "avg_execution_time_ms": 5529.5,
            "total_tokens": 9137,
            "num_trials": 25
        },
        "hierarchical": {
            "metrics": {
                "decision_attribution_rate": 0.72,
                "explainability_score": 0.742,
                "audit_completeness": 0.604,
                "responsibility_accuracy": 0.928,
                "avg_confidence": 0.75
            },
            "overall": 0.738,
            "avg_execution_time_ms": 5572.6,
            "total_tokens": 9395,
            "num_trials": 25
        }
    }, 33214

RESULTS, TOTAL_TOKENS = load_results()

# Display names and colors
DISPLAY_INFO = {
    "tom": {"name": "Theory of Mind", "color": "#2ecc71", "emoji": "🧠"},
    "marl": {"name": "MARL", "color": "#e74c3c", "emoji": "🤖"},
    "hierarchical": {"name": "Hierarchical", "color": "#3498db", "emoji": "📊"}
}

# Title
st.title("🔬 MAS Accountability Comparison")
st.markdown("*Comparing Theory of Mind, MARL, and Hierarchical Supervision*")

# Experiment info
num_trials = RESULTS.get("tom", {}).get("num_trials", 25)
st.info(f"📈 **Experiment Stats**: {num_trials} trials per methodology | {num_trials * 3} total trials | {TOTAL_TOKENS:,} tokens used")

# Results Summary
st.header("📊 Results Summary")

col1, col2, col3 = st.columns(3)

for col, key in zip([col1, col2, col3], ["tom", "marl", "hierarchical"]):
    with col:
        info = DISPLAY_INFO[key]
        data = RESULTS[key]
        
        st.markdown(f"### {info['emoji']} {info['name']}")
        
        overall = data.get("overall", 0)
        st.metric("Overall Score", f"{overall:.1%}")
        
        metrics = data.get("metrics", {})
        
        # Rename for display
        display_metrics = {
            "Decision Attribution": metrics.get("decision_attribution_rate", 0),
            "Explainability": metrics.get("explainability_score", 0),
            "Audit Completeness": metrics.get("audit_completeness", 0),
            "Responsibility Accuracy": metrics.get("responsibility_accuracy", 0)
        }
        
        for metric_name, value in display_metrics.items():
            st.progress(value, text=f"{metric_name}: {value:.0%}")
        
        # Additional stats
        st.caption(f"Tokens: {data.get('total_tokens', 0):,} | Time: {data.get('avg_execution_time_ms', 0):.0f}ms")

# Winner determination
winner_key = max(RESULTS.keys(), key=lambda k: RESULTS[k].get("overall", 0))
winner_info = DISPLAY_INFO[winner_key]
winner_score = RESULTS[winner_key].get("overall", 0)

st.success(f"🏆 **Winner: {winner_info['name']}** with {winner_score:.1%} overall accountability score")

# Detailed Comparison Table
st.header("📋 Detailed Comparison")

comparison_data = []
for key in ["tom", "marl", "hierarchical"]:
    info = DISPLAY_INFO[key]
    data = RESULTS[key]
    metrics = data.get("metrics", {})
    
    comparison_data.append({
        "Methodology": info["name"],
        "Decision Attribution": f"{metrics.get('decision_attribution_rate', 0):.1%}",
        "Explainability": f"{metrics.get('explainability_score', 0):.1%}",
        "Audit Completeness": f"{metrics.get('audit_completeness', 0):.1%}",
        "Responsibility": f"{metrics.get('responsibility_accuracy', 0):.1%}",
        "Overall": f"{data.get('overall', 0):.1%}",
        "Tokens": f"{data.get('total_tokens', 0):,}",
        "Trials": data.get('num_trials', 0)
    })

st.table(comparison_data)

# Key Findings
st.header("🔍 Key Findings")

st.markdown("""
| Finding | Detail |
|---------|--------|
| **Best Decision Attribution** | Theory of Mind (98.0%) - explicit belief tracking |
| **Best Explainability** | Theory of Mind (88.8%) - "I believe..." statements |
| **Best Audit Trail** | MARL (69.6%) - but lacks rationale |
| **Best Responsibility Assignment** | Hierarchical (92.8%) - clear chain of command |
| **Worst for Accountability** | MARL (39.4%) - black-box decisions |
""")

# Recommendations
st.header("💡 Recommendations")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("""
    **Choose ToM when:**
    - Decision explainability is paramount
    - Need to trace reasoning chains
    - Stakeholders need to understand "why"
    """)

with col2:
    st.info("""
    **Choose Hierarchical when:**
    - Audit compliance is critical
    - Clear responsibility assignment needed
    - Chain of command is important
    """)

with col3:
    st.warning("""
    **Avoid MARL when:**
    - Accountability is required
    - Decisions need explanation
    - Audits may be performed
    """)

# Figures
st.header("📈 Visualizations")

if os.path.exists("figures"):
    col1, col2 = st.columns(2)
    with col1:
        if os.path.exists("figures/fig1_metrics_comparison.png"):
            st.image("figures/fig1_metrics_comparison.png", caption="Metrics Comparison")
    with col2:
        if os.path.exists("figures/fig3_overall_ranking.png"):
            st.image("figures/fig3_overall_ranking.png", caption="Overall Ranking")
    
    # Radar chart full width
    if os.path.exists("figures/fig2_radar_comparison.png"):
        st.image("figures/fig2_radar_comparison.png", caption="Accountability Profiles", use_container_width=True)
else:
    st.warning("Figures not found. Run `python generate_paper.py` to generate them.")

# Methodology Overview
with st.expander("📖 Methodology Overview"):
    st.markdown("""
    ### How Metrics are Calculated
    
    **Overall Score Formula:**
    ```
    Overall = (0.30 × DAR) + (0.25 × ES) + (0.25 × AC) + (0.20 × RA)
    ```
    
    | Metric | Weight | Description |
    |--------|--------|-------------|
    | Decision Attribution Rate (DAR) | 30% | % of decisions with clear owner and rationale |
    | Explainability Score (ES) | 25% | Quality of decision explanations |
    | Audit Completeness (AC) | 25% | % of events properly logged |
    | Responsibility Accuracy (RA) | 20% | Accuracy of responsibility assignment |
    
    For detailed methodology, see `EVALUATION_METHODOLOGY.md`.
    """)

# Footer
st.markdown("---")
st.caption(f"Built with AutoGen + Groq API | {num_trials} trials per methodology | {TOTAL_TOKENS:,} total tokens")
