"""
pages/p1_ehvi.py
================
Section 1 – Environmental Health Vulnerability Index (EHVI)
Renders bar chart, ranked table, and radar overlay.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.chart_utils import (
    apply_layout, PALETTE_RISK, ACCENT_TEAL, ACCENT_AMBER,
    ACCENT_CRIMSON, ACCENT_INDIGO, DARK_BG, DARK_CARD, DARK_TEXT, DARK_LINE
)


def render(data: dict, theme: str):
    df: pd.DataFrame = data["ehvi"]

    st.markdown("""
    <div class="section-header">
        <span class="section-icon"></span>
        <div>
            <h2>Environmental Health Vulnerability Index <span class="badge">EHVI</span></h2>
            <p class="section-desc">
                A composite index integrating air pollution, deforestation, climate stress,
                population density, and public awareness across Indian states.
                <br><em>Formula: EHVI = (P + D + C + PD − A) / 5</em>
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── KPI row ──────────────────────────────────────────────────────────────
    col1, col2, col3, col4 = st.columns(4)
    critical = (df["Risk_Tier"] == "Critical").sum()
    high     = (df["Risk_Tier"] == "High").sum()
    mean_ehvi = df["EHVI"].mean()
    worst     = df.iloc[0]["State"]

    with col1:
        st.markdown(f"""<div class="kpi-card kpi-red">
            <div class="kpi-val">{critical}</div>
            <div class="kpi-lbl">Critical Risk States</div></div>""",
            unsafe_allow_html=True)
    with col2:
        st.markdown(f"""<div class="kpi-card kpi-amber">
            <div class="kpi-val">{high}</div>
            <div class="kpi-lbl">High Risk States</div></div>""",
            unsafe_allow_html=True)
    with col3:
        st.markdown(f"""<div class="kpi-card kpi-teal">
            <div class="kpi-val">{mean_ehvi:.1f}</div>
            <div class="kpi-lbl">National Mean EHVI</div></div>""",
            unsafe_allow_html=True)
    with col4:
        st.markdown(f"""<div class="kpi-card kpi-purple">
            <div class="kpi-val kpi-sm">{worst}</div>
            <div class="kpi-lbl">Highest Vulnerability</div></div>""",
            unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Horizontal bar chart ─────────────────────────────────────────────────
    df_plot = df.sort_values("EHVI")
    color_map = {"Low": "#2ecc71", "Moderate": "#f1c40f",
                 "High": "#e67e22", "Critical": "#e74c3c"}
    colors = df_plot["Risk_Tier"].astype(object).map(color_map).fillna("#888")

    fig_bar = go.Figure(go.Bar(
        x=df_plot["EHVI"], y=df_plot["State"],
        orientation="h",
        marker=dict(color=colors, line=dict(width=0)),
        text=df_plot["EHVI"].round(1),
        textposition="outside",
        textfont=dict(size=10),
        hovertemplate="<b>%{y}</b><br>EHVI: %{x:.2f}<extra></extra>",
    ))
    apply_layout(fig_bar, "EHVI Score by State — All India", theme, height=700)
    fig_bar.update_layout(
        xaxis_title="EHVI Score (0–100)",
        yaxis_title="",
        xaxis_range=[0, 110],
        showlegend=False,
    )
    st.plotly_chart(fig_bar, use_container_width=True)

    # ── Legend explanation ────────────────────────────────────────────────────
    st.markdown("""
    <div class="legend-row">
        <span class="leg-dot" style="background:#2ecc71"></span><span>Low (0–40)</span>
        <span class="leg-dot" style="background:#f1c40f"></span><span>Moderate (40–55)</span>
        <span class="leg-dot" style="background:#e67e22"></span><span>High (55–70)</span>
        <span class="leg-dot" style="background:#e74c3c"></span><span>Critical (70–100)</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ── Sub-indicator breakdown heatmap ─────────────────────────────────────
    st.markdown("#### Sub-indicator Breakdown (Top 15 Vulnerable States)")
    top15 = df.head(15)
    heat_cols = ["Air_Pollution_Index", "Deforestation_Rate",
                 "Climate_Stress", "Population_Density_Score", "Awareness_Score"]
    heat_labels = ["Air Pollution", "Deforestation", "Climate Stress",
                   "Pop. Density", "Awareness ↑"]
    z = top15[heat_cols].values

    fig_heat = go.Figure(go.Heatmap(
        z=z,
        x=heat_labels,
        y=top15["State"].tolist(),
        colorscale="RdYlGn_r",
        zmin=10, zmax=95,
        text=z.round(1),
        texttemplate="%{text}",
        hovertemplate="<b>%{y}</b><br>%{x}: %{z:.1f}<extra></extra>",
        colorbar=dict(title="Score", thickness=12, len=0.8),
    ))
    apply_layout(fig_heat, "Sub-indicator Scores — Top 15 Vulnerable States",
                 theme, height=460)
    fig_heat.update_layout(xaxis_title="", yaxis_title="",
                            yaxis_autorange="reversed")
    st.plotly_chart(fig_heat, use_container_width=True)

    st.markdown("""
    <div class="insight-box">
        <strong>Observation:</strong> Awareness scores (inverted in the EHVI formula)
        reveal a consistent deficit in northern and eastern states. States with high
        air pollution and population density—such as Delhi and Uttar Pradesh—record
        the most acute vulnerability, consistent with CPCB and NFHS-5 data patterns.
        The north-eastern states show elevated deforestation scores despite lower
        industrial pollution, reflecting a distinct ecological stress pathway.
    </div>
    """, unsafe_allow_html=True)
