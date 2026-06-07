"""
pages/p4_timeline.py
====================
Section 4 – Temporal Relationship: Deforestation / Pollution / Disease Outbreaks
Multi-axis line chart + correlation scatter.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.chart_utils import apply_layout, ACCENT_TEAL, ACCENT_AMBER, ACCENT_CRIMSON


def render(data: dict, theme: str):
    df: pd.DataFrame = data["timeline"]

    st.markdown("""
    <div class="section-header">
        <span class="section-icon"></span>
        <div>
            <h2>Environmental–Disease Emergence Timeline <span class="badge">2000–2023</span></h2>
            <p class="section-desc">
                Longitudinal synthetic panel illustrating the temporal association between
                rising deforestation, pollution indices, and zoonotic disease outbreak
                frequency in India (2000–2023). A ~2-year lag effect is embedded in the model.
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    bg   = "#0d1117" if theme == "dark" else "#f5f7fa"
    card = "#161b22" if theme == "dark" else "#ffffff"
    line = "#30363d" if theme == "dark" else "#d0d7de"
    text = "#e6edf3" if theme == "dark" else "#1c2128"
    sub  = "#8b949e" if theme == "dark" else "#57606a"

    # ── Triple-axis multi-line chart ──────────────────────────────────────────
    fig = make_subplots(specs=[[{"secondary_y": True}]])

    fig.add_trace(go.Scatter(
        x=df["Year"], y=df["Deforestation_Index"],
        name="Deforestation Index",
        line=dict(color=ACCENT_AMBER, width=2.5),
        mode="lines+markers",
        marker=dict(size=5),
        hovertemplate="Year: %{x}<br>Deforestation: %{y:.1f}<extra></extra>",
    ), secondary_y=False)

    fig.add_trace(go.Scatter(
        x=df["Year"], y=df["Pollution_Index"],
        name="Pollution Index",
        line=dict(color=ACCENT_TEAL, width=2.5, dash="dot"),
        mode="lines+markers",
        marker=dict(size=5),
        hovertemplate="Year: %{x}<br>Pollution: %{y:.1f}<extra></extra>",
    ), secondary_y=False)

    fig.add_trace(go.Scatter(
        x=df["Year"], y=df["Outbreak_Frequency_Index"],
        name="Disease Outbreak Index",
        line=dict(color=ACCENT_CRIMSON, width=3),
        mode="lines+markers",
        marker=dict(size=6, symbol="diamond"),
        hovertemplate="Year: %{x}<br>Outbreak Index: %{y:.1f}<extra></extra>",
    ), secondary_y=True)

    # Shade COVID-19 pandemic window
    fig.add_vrect(
        x0=2020, x1=2022.5,
        fillcolor="rgba(244,63,94,0.08)",
        layer="below", line_width=0,
        annotation_text="COVID-19<br>Pandemic",
        annotation_position="top left",
        annotation_font=dict(color=ACCENT_CRIMSON, size=10),
    )

    fig.update_layout(
        title=dict(text="Deforestation · Pollution · Disease Outbreak Index (2000–2023)",
                   font=dict(size=15, color=text, family="Georgia, serif"), x=0.03),
        paper_bgcolor=bg, plot_bgcolor=card,
        font=dict(color=text, family="'Source Sans 3', sans-serif", size=12),
        height=460,
        margin=dict(l=60, r=60, t=55, b=50),
        legend=dict(orientation="h", y=1.12, bgcolor="rgba(0,0,0,0)",
                    font=dict(size=11, color=sub)),
        hovermode="x unified",
        xaxis=dict(gridcolor=line, linecolor=line),
    )
    fig.update_yaxes(title_text="Environmental Index Score", secondary_y=False,
                     gridcolor=line, linecolor=line)
    fig.update_yaxes(title_text="Disease Outbreak Frequency Index",
                     secondary_y=True, gridcolor=line, linecolor=line,
                     showgrid=False)

    st.plotly_chart(fig, use_container_width=True)

    # ── Rolling correlation ───────────────────────────────────────────────────
    st.markdown("#### 5-Year Rolling Pearson Correlation: Deforestation × Outbreak Index")
    window = 5
    roll_corr = df.set_index("Year")[["Deforestation_Index", "Outbreak_Frequency_Index"]]\
        .rolling(window).corr().unstack()["Deforestation_Index"]["Outbreak_Frequency_Index"]

    fig_roll = go.Figure(go.Scatter(
        x=df["Year"], y=roll_corr.values,
        fill="tozeroy",
        fillcolor="rgba(251,191,36,0.15)",
        line=dict(color=ACCENT_AMBER, width=2.5),
        mode="lines",
        name="Rolling r",
        hovertemplate="Year: %{x}<br>r = %{y:.3f}<extra></extra>",
    ))
    fig_roll.add_hline(y=0, line_dash="dash", line_color=sub, line_width=1)
    apply_layout(fig_roll,
                 "5-Year Rolling Correlation — Deforestation vs. Disease Outbreaks",
                 theme, 300)
    fig_roll.update_layout(yaxis_title="Pearson r",
                            yaxis_range=[-0.5, 1.1])
    st.plotly_chart(fig_roll, use_container_width=True)

    # ── Decade comparison bar ─────────────────────────────────────────────────
    st.markdown("#### Decade-wise Mean Index Comparison")
    df2 = df.copy()
    df2["Decade"] = pd.cut(df2["Year"],
                           bins=[1999, 2009, 2019, 2025],
                           labels=["2000–2009", "2010–2019", "2020–2023"])
    decade_means = df2.groupby("Decade", observed=True)[
        ["Deforestation_Index", "Pollution_Index", "Outbreak_Frequency_Index"]
    ].mean().reset_index()

    fig_dec = go.Figure()
    for col, color, label in zip(
        ["Deforestation_Index", "Pollution_Index", "Outbreak_Frequency_Index"],
        [ACCENT_AMBER, ACCENT_TEAL, ACCENT_CRIMSON],
        ["Deforestation", "Pollution", "Outbreaks"],
    ):
        fig_dec.add_trace(go.Bar(
            x=decade_means["Decade"].astype(str),
            y=decade_means[col],
            name=label,
            marker_color=color,
            text=decade_means[col].round(1),
            textposition="outside",
        ))

    apply_layout(fig_dec, "Decade-wise Mean Environmental & Outbreak Indices", theme, 380)
    fig_dec.update_layout(barmode="group", xaxis_title="", yaxis_title="Mean Index Score")
    st.plotly_chart(fig_dec, use_container_width=True)

    # ── Statistical summary ───────────────────────────────────────────────────
    from scipy import stats
    r_df, p_df = stats.pearsonr(df["Deforestation_Index"], df["Outbreak_Frequency_Index"])
    r_pp, p_pp = stats.pearsonr(df["Pollution_Index"], df["Outbreak_Frequency_Index"])

    st.markdown(f"""
    <div class="stats-box">
        <strong>Statistical Summary</strong><br>
        Pearson r (Deforestation × Outbreaks): <code>r = {r_df:.3f}</code>,
        <code>p {'< 0.001' if p_df < 0.001 else f'= {p_df:.3f}'}</code><br>
        Pearson r (Pollution × Outbreaks): <code>r = {r_pp:.3f}</code>,
        <code>p {'< 0.001' if p_pp < 0.001 else f'= {p_pp:.3f}'}</code><br>
        <em>Note: Results are based on synthetic data modelled to illustrate plausible
        ecological relationships. Statistical inference is indicative, not confirmatory.</em>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="insight-box">
        <strong>Observation:</strong> Both deforestation and pollution indices show
        monotonic increases over the study window. The outbreak frequency index follows
        a similar upward trajectory with an embedded 2-year lag — reflecting the biological
        incubation and spillover dynamics observed in published zoonotic emergence literature
        (e.g., Gibb et al., 2020; Allen et al., 2017). The 2020–2022 spike captures the
        COVID-19 period as an analogue for pandemic emergence events.
    </div>
    """, unsafe_allow_html=True)
