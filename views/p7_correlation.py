"""
pages/p7_correlation.py
=======================
Section 7 – Correlation & Statistical Analysis
Full correlation heatmap + scatter matrix + radar overlay.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from scipy import stats
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.chart_utils import apply_layout, PALETTE_MULTI, ACCENT_TEAL, ACCENT_AMBER


LABELS = {
    "Air_Pollution_Index":        "Air Pollution",
    "Deforestation_Rate":         "Deforestation",
    "Climate_Stress":             "Climate Stress",
    "Population_Density_Score":   "Pop. Density",
    "Awareness_Score":            "Awareness",
    "EHVI":                       "EHVI",
}


def hex_to_rgba(hex_str: str, alpha: float) -> str:
    """Converts a hex color string to an rgba string recognized by Plotly."""
    hex_str = hex_str.lstrip('#')
    r, g, b = tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))
    return f"rgba({r}, {g}, {b}, {alpha})"


def render(data: dict, theme: str):
    df: pd.DataFrame = data["correlation"]
    radar: dict       = data["radar"]

    st.markdown("""
    <div class="section-header">
        <span class="section-icon"></span>
        <div>
            <h2>Correlation &amp; Statistical Analysis</h2>
            <p class="section-desc">
                Pearson correlation matrix, scatter plots, and multi-state radar overlays
                for EHVI sub-indicators across all Indian states.
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    bg   = "#0d1117" if theme == "dark" else "#f5f7fa"
    card = "#161b22" if theme == "dark" else "#ffffff"
    line = "#30363d" if theme == "dark" else "#d0d7de"
    text = "#e6edf3" if theme == "dark" else "#1c2128"
    sub  = "#8b949e" if theme == "dark" else "#57606a"

    col1, col2 = st.columns([1.2, 0.8])

    # ── Correlation heatmap ───────────────────────────────────────────────────
    with col1:
        corr = df.corr(numeric_only=True)
        pretty_cols = [LABELS.get(c, c) for c in corr.columns]

        fig_corr = go.Figure(go.Heatmap(
            z=corr.values,
            x=pretty_cols,
            y=pretty_cols,
            colorscale="RdBu",
            zmin=-1, zmax=1,
            text=corr.values.round(2),
            texttemplate="<b>%{text}</b>",
            textfont=dict(size=11),
            hovertemplate="<b>%{x}</b> × <b>%{y}</b><br>r = %{z:.3f}<extra></extra>",
            colorbar=dict(title="r", thickness=12, len=0.8),
        ))
        apply_layout(fig_corr, "Pearson Correlation Matrix — EHVI Indicators", theme, 430)
        fig_corr.update_layout(xaxis_tickangle=-30)
        st.plotly_chart(fig_corr, use_container_width=True)

    # ── Key pairwise correlations ─────────────────────────────────────────────
    with col2:
        st.markdown("**Key Pairwise r Values**")
        pairs = [
            ("Air_Pollution_Index", "EHVI"),
            ("Deforestation_Rate",  "EHVI"),
            ("Climate_Stress",      "EHVI"),
            ("Awareness_Score",     "EHVI"),
            ("Air_Pollution_Index", "Deforestation_Rate"),
            ("Climate_Stress",      "Population_Density_Score"),
        ]
        rows = []
        for a, b in pairs:
            r, p = stats.pearsonr(df[a], df[b])
            sig = "***" if p < 0.001 else ("**" if p < 0.01 else ("*" if p < 0.05 else "ns"))
            rows.append({
                "Variable A": LABELS.get(a, a),
                "Variable B": LABELS.get(b, b),
                "r": round(r, 3),
                "p-value": f"{'< 0.001' if p < 0.001 else round(p, 3)}",
                "Sig.": sig,
            })
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

        st.markdown("""
        <div style="font-size:0.78rem; color:#8b949e; margin-top:6px;">
        *** p &lt; 0.001 &nbsp;·&nbsp; ** p &lt; 0.01 &nbsp;·&nbsp;
        * p &lt; 0.05 &nbsp;·&nbsp; ns = not significant
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # ── Scatter: Pollution vs EHVI ────────────────────────────────────────────
    ehvi_df: pd.DataFrame = data["ehvi"]
    col_a, col_b = st.columns(2)

    with col_a:
        fig_sc1 = px.scatter(
            ehvi_df, x="Air_Pollution_Index", y="EHVI",
            color="Risk_Tier",
            color_discrete_map={"Low": "#2ecc71", "Moderate": "#f1c40f",
                                 "High": "#e67e22", "Critical": "#e74c3c"},
            hover_name="State", size="EHVI",
            trendline="ols",
            labels={"Air_Pollution_Index": "Air Pollution Index", "EHVI": "EHVI Score"},
        )
        apply_layout(fig_sc1, "Air Pollution × EHVI", theme, 380)
        st.plotly_chart(fig_sc1, use_container_width=True)

    with col_b:
        fig_sc2 = px.scatter(
            ehvi_df, x="Awareness_Score", y="EHVI",
            color="Risk_Tier",
            color_discrete_map={"Low": "#2ecc71", "Moderate": "#f1c40f",
                                 "High": "#e67e22", "Critical": "#e74c3c"},
            hover_name="State", size="EHVI",
            trendline="ols",
            labels={"Awareness_Score": "Public Awareness Score ↑", "EHVI": "EHVI Score"},
        )
        apply_layout(fig_sc2, "Public Awareness × EHVI (Protective Factor)", theme, 380)
        st.plotly_chart(fig_sc2, use_container_width=True)

    st.markdown("---")

    # ── Multi-state radar overlay ─────────────────────────────────────────────
    st.markdown("#### Multi-State Radar Overlay — EHVI Sub-indicators")
    categories = ["Air Pollution", "Deforestation", "Climate Stress",
                  "Pop. Density", "Awareness"]
    cats_closed = categories + [categories[0]]

    fig_rad = go.Figure()
    colors  = ["#e74c3c", "#3498db", "#2ecc71", "#f1c40f", "#9b59b6", "#e67e22"]

    for (state, vals), color in zip(radar.items(), colors):
        vals_closed = vals + [vals[0]]
        fig_rad.add_trace(go.Scatterpolar(
            r=vals_closed,
            theta=cats_closed,
            fill="toself",
            fillcolor=hex_to_rgba(color, 0.12),  # Safely handles hex color to rgba conversion
            line=dict(color=color, width=2),
            name=state,
        ))

    fig_rad.update_layout(
        polar=dict(
            bgcolor=card,
            radialaxis=dict(visible=True, range=[0, 100],
                            gridcolor=line, linecolor=line,
                            tickfont=dict(color=sub, size=9)),
            angularaxis=dict(gridcolor=line, linecolor=line,
                             tickfont=dict(color=text, size=11)),
        ),
        paper_bgcolor=bg,
        legend=dict(font=dict(color=text, size=11), bgcolor="rgba(0,0,0,0)"),
        height=500,
        title=dict(
            text="Sub-indicator Profile — Selected States",
            font=dict(size=15, color=text, family="Georgia, serif"), x=0.5, xanchor="center",
        ),
        margin=dict(l=60, r=60, t=65, b=40),
    )
    st.plotly_chart(fig_rad, use_container_width=True)

    st.markdown("""
    <div class="insight-box">
        <strong>Statistical Note:</strong> The strong positive correlation between
        air pollution and EHVI (expected r &gt; 0.8) validates the index's internal
        consistency. The negative correlation of awareness with EHVI confirms its role
        as a protective factor. The radar overlay reveals that Kerala's relatively high
        awareness offsets moderate pollution scores, while Uttar Pradesh's combination
        of high pollution and high population density drives its extreme EHVI.
        All correlations should be interpreted with appropriate caution given the
        `synthetic` nature of the data.
    </div>
    """, unsafe_allow_html=True)