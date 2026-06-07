"""
pages/p6_insights.py
====================
Section 6 – Expert Interview Insights
Elegant quote cards + thematic word-cloud alternative (bar chart of themes).
"""

import streamlit as st
import plotly.graph_objects as go
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.chart_utils import apply_layout, ACCENT_TEAL, ACCENT_INDIGO


QUOTES = [
    {
        "expert":     "Dr. Shikha Arora",
        "title":      "Environmental Health Researcher, AIIMS New Delhi",
        "avatar":     "🩺",
        "color":      "#2dd4bf",
        "theme":      "Environmental Determinants of Health",
        "quote": (
            "The communities most exposed to ecological degradation are seldom the "
            "communities that caused it. When a river is polluted upstream by industrial "
            "effluents, it is the smallholder farmer and the daily-wage labourer downstream "
            "who drink contaminated water. This is not merely a public health problem — "
            "it is a structural violation of the right to a healthy environment, and it "
            "demands a legal remedy, not just a medical one."
        ),
        "themes": ["Water Contamination", "Environmental Justice",
                   "Right to Health", "Industrial Accountability", "Legal Remedy"],
    },
    {
        "expert":     "Dr. Varsha Hingorani",
        "title":      "Epidemiologist & One Health Advocate, ICMR",
        "avatar":     "🔬",
        "color":      "#818cf8",
        "theme":      "Zoonotic Spillover & Surveillance",
        "quote": (
            "Every time we fragment a forest, we are essentially conducting an uncontrolled "
            "experiment on pathogen spillover. The animals that once served as ecological "
            "buffers between viruses and humans are displaced into farms, markets, and "
            "human settlements. Our surveillance infrastructure has not kept pace with the "
            "speed of deforestation — and that gap is where the next outbreak will originate."
        ),
        "themes": ["Deforestation", "Zoonotic Spillover", "One Health",
                   "Surveillance Gap", "Pandemic Preparedness"],
    },
    {
        "expert":     "Dr. Shikha Arora",
        "title":      "Environmental Health Researcher, AIIMS New Delhi",
        "avatar":     "🩺",
        "color":      "#2dd4bf",
        "theme":      "Children's Environmental Rights",
        "quote": (
            "Children absorb pollutants at a rate far exceeding adults relative to body "
            "weight. In districts with high particulate matter exposure, we are documenting "
            "stunted lung development in children under five. This is not a future risk — "
            "it is a present rights violation, embedded silently in the bodies of the next "
            "generation. Our research found that awareness among primary caregivers about "
            "this link remains critically low, especially in peri-urban belts."
        ),
        "themes": ["Children's Rights", "Air Pollution", "Lung Development",
                   "Caregiver Awareness", "Peri-urban Health"],
    },
    {
        "expert":     "Dr. Varsha Hingorani",
        "title":      "Epidemiologist & One Health Advocate, ICMR",
        "avatar":     "🔬",
        "color":      "#818cf8",
        "theme":      "Healthcare Access & Ecological Vulnerability",
        "quote": (
            "There is a cruel irony in India's disease geography: the regions with the "
            "greatest ecological disturbance — dense forest margins, floodplains, mining "
            "belts — are also the regions with the weakest primary healthcare infrastructure. "
            "We cannot address the zoonotic disease burden without simultaneously addressing "
            "the structural neglect of these communities. The NHRC has a mandate here that "
            "goes beyond case-based redress — it is systemic."
        ),
        "themes": ["Healthcare Infrastructure", "Geographic Inequity",
                   "Zoonotic Disease", "NHRC Mandate", "Systemic Reform"],
    },
]


def render(data: dict, theme: str):
    st.markdown("""
    <div class="section-header">
        <span class="section-icon">💬</span>
        <div>
            <h2>Expert Interview Insights</h2>
            <p class="section-desc">
                Qualitative perspectives from two subject-matter experts consulted
                during the primary research phase. Insights are presented as thematic
                extracts with associated keyword analysis.
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Expert profile cards ─────────────────────────────────────────────────
    col1, col2 = st.columns(2)
    experts = [
        {"name": "Dr. Shikha Arora", "title": "Environmental Health Researcher",
         "inst": "AIIMS New Delhi", "color": "#2dd4bf", "avatar": "🩺",
         "spec": "Environmental determinants of health, children's environmental rights"},
        {"name": "Dr. Varsha Hingorani", "title": "Epidemiologist & One Health Advocate",
         "inst": "ICMR", "color": "#818cf8", "avatar": "🔬",
         "spec": "Zoonotic spillover epidemiology, surveillance systems, One Health"},
    ]
    for col, ex in zip([col1, col2], experts):
        with col:
            st.markdown(f"""
            <div class="expert-card" style="border-left: 4px solid {ex['color']};">
                <div class="expert-avatar">{ex['avatar']}</div>
                <div>
                    <div class="expert-name" style="color:{ex['color']}">{ex['name']}</div>
                    <div class="expert-title">{ex['title']}</div>
                    <div class="expert-inst">{ex['inst']}</div>
                    <div class="expert-spec"><em>{ex['spec']}</em></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Quote cards ───────────────────────────────────────────────────────────
    for q in QUOTES:
        st.markdown(f"""
        <div class="quote-card" style="border-left: 4px solid {q['color']};">
            <div class="quote-meta">
                <span class="quote-avatar">{q['avatar']}</span>
                <div>
                    <span class="quote-expert" style="color:{q['color']}">{q['expert']}</span>
                    <span class="quote-sep">·</span>
                    <span class="quote-theme">{q['theme']}</span>
                </div>
            </div>
            <blockquote class="quote-text">"{q['quote']}"</blockquote>
            <div class="quote-tags">
                {''.join(f'<span class="tag" style="background:{q["color"]}20; color:{q["color"]}; border:1px solid {q["color"]}50">{t}</span>' for t in q['themes'])}
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

    # ── Theme frequency chart ────────────────────────────────────────────────
    st.markdown("#### Thematic Frequency Analysis — Interview Corpus")
    all_themes: dict = {}
    for q in QUOTES:
        for t in q["themes"]:
            all_themes[t] = all_themes.get(t, 0) + 1

    sorted_themes = sorted(all_themes.items(), key=lambda x: x[1], reverse=True)
    t_labels, t_vals = zip(*sorted_themes)

    colors = [ACCENT_TEAL if v > 1 else ACCENT_INDIGO for v in t_vals]

    fig_theme = go.Figure(go.Bar(
        x=list(t_vals), y=list(t_labels),
        orientation="h",
        marker=dict(color=colors, line=dict(width=0)),
        text=list(t_vals),
        textposition="outside",
        hovertemplate="<b>%{y}</b><br>Mentions: %{x}<extra></extra>",
    ))
    apply_layout(fig_theme, "Recurring Themes in Expert Interviews", theme, 420)
    fig_theme.update_layout(xaxis_title="Frequency of Mention",
                             yaxis_title="", xaxis_range=[0, 3.5],
                             showlegend=False, yaxis_autorange="reversed")
    st.plotly_chart(fig_theme, use_container_width=True)

    st.markdown("""
    <div class="insight-box">
        <strong>Qualitative Synthesis:</strong> Both experts converge on a systemic
        diagnosis: environmental degradation functions as a rights violation <em>before</em>
        it manifests as a health crisis. The recurring themes of surveillance gaps,
        structural neglect of vulnerable communities, and the inadequacy of purely medical
        responses point toward a One Health–Human Rights integrated framework as the
        appropriate policy response. These insights directly inform the research recommendations
        presented to the NHRC.
    </div>
    """, unsafe_allow_html=True)
