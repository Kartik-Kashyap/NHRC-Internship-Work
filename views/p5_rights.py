"""
pages/p5_rights.py
==================
Section 5 – Human Rights Impact Panel
Heatmap of rights deficit scores + radar chart by typology.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.chart_utils import apply_layout, PALETTE_RIGHTS, ACCENT_CRIMSON


DIMENSIONS = [
    "Right to Health",
    "Access to Clean Water",
    "Nutritional Security",
    "Sanitation Access",
    "Biodiversity & Livelihood",
]

TYPOLOGY_COLORS = [
    "#e74c3c", "#e67e22", "#f1c40f",
    "#9b59b6", "#3498db", "#2ecc71"
]


def hex_to_rgba(hex_str: str, alpha: float) -> str:
    """Converts a hex color string to an rgba string recognized by Plotly."""
    hex_str = hex_str.lstrip('#')
    r, g, b = tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))
    return f"rgba({r}, {g}, {b}, {alpha})"


def render(data: dict, theme: str):
    df: pd.DataFrame = data["rights"]

    st.markdown("""
    <div class="section-header">
        <span class="section-icon"></span>
        <div>
            <h2>Human Rights Impact Panel</h2>
            <p class="section-desc">
                Deficit scores (0–100, higher = worse) across five rights dimensions
                for six environmentally stressed state typologies.
                Grounded in Article 21 (right to life/health), Article 47 (nutrition &
                public health), and ICESCR Article 12 (right to health).
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    typologies = df["Typology"].unique().tolist()
    pivot = df.pivot(index="Typology", columns="Dimension", values="Deficit_Score")

    # ── Heatmap ───────────────────────────────────────────────────────────────
    z = pivot[DIMENSIONS].values
    fig_heat = go.Figure(go.Heatmap(
        z=z,
        x=DIMENSIONS,
        y=[t.replace("\n", " ") for t in pivot.index.tolist()],
        colorscale="RdYlGn_r",
        zmin=10, zmax=95,
        text=z.round(1),
        texttemplate="<b>%{text}</b>",
        textfont=dict(size=11),
        hovertemplate="<b>%{y}</b><br>%{x}: %{z:.1f}<extra></extra>",
        colorbar=dict(title="Deficit<br>Score", thickness=14, len=0.85,
                      tickvals=[15, 35, 55, 75, 90],
                      ticktext=["Minimal", "Low", "Moderate", "High", "Critical"]),
    ))
    apply_layout(fig_heat, "Rights Deficit Matrix by State Typology", "dark" if True else "light", 400)
    apply_layout(fig_heat, "Rights Deficit Heatmap — Typology × Dimension", theme, 400)
    fig_heat.update_layout(
        xaxis_title="",
        yaxis_title="",
        xaxis_tickangle=-20,
    )
    st.plotly_chart(fig_heat, use_container_width=True)

    st.markdown("---")

    # ── Radar charts ──────────────────────────────────────────────────────────
    st.markdown("#### Rights Deficit Radar — By Typology")
    col1, col2 = st.columns(2)

    cats = DIMENSIONS + [DIMENSIONS[0]]  # close the radar loop

    for idx, (typ, color) in enumerate(zip(typologies, TYPOLOGY_COLORS)):
        row_vals = pivot.loc[typ, DIMENSIONS].tolist()
        vals_closed = row_vals + [row_vals[0]]

        # Fixed color mutation logic using the hex_to_rgba helper function
        if color.startswith("rgb"):
            fill_color = color.replace(")", ", 0.25)").replace("rgb", "rgba")
        elif color.startswith("#"):
            fill_color = hex_to_rgba(color, 0.25)
        else:
            fill_color = color

        fig_rad = go.Figure(go.Scatterpolar(
            r=vals_closed,
            theta=cats,
            fill="toself",
            fillcolor=fill_color,
            line=dict(color=color, width=2),
            name=typ.replace("\n", " "),
        ))

        bg   = "#0d1117" if theme == "dark" else "#f5f7fa"
        text_c = "#e6edf3" if theme == "dark" else "#1c2128"
        line_c = "#30363d" if theme == "dark" else "#d0d7de"

        fig_rad.update_layout(
            polar=dict(
                bgcolor="#161b22" if theme == "dark" else "#ffffff",
                radialaxis=dict(visible=True, range=[0, 100],
                                gridcolor=line_c, linecolor=line_c,
                                tickfont=dict(color=text_c, size=9)),
                angularaxis=dict(gridcolor=line_c, linecolor=line_c,
                                 tickfont=dict(color=text_c, size=10)),
            ),
            paper_bgcolor=bg,
            showlegend=False,
            height=320,
            title=dict(text=typ.replace("\n", " "),
                       font=dict(size=12, color=color, family="Georgia, serif"),
                       x=0.5, xanchor="center"),
            margin=dict(l=40, r=40, t=50, b=30),
        )

        col = col1 if idx % 2 == 0 else col2
        with col:
            st.plotly_chart(fig_rad, use_container_width=True)

    # ── Mean deficit bar ──────────────────────────────────────────────────────
    mean_by_dim = df.groupby("Dimension")["Deficit_Score"].mean().reindex(DIMENSIONS)
    fig_bar = go.Figure(go.Bar(
        x=mean_by_dim.index,
        y=mean_by_dim.values,
        marker=dict(color=PALETTE_RIGHTS, line=dict(width=0)),
        text=mean_by_dim.round(1),
        textposition="outside",
        hovertemplate="<b>%{x}</b><br>Mean Deficit: %{y:.1f}<extra></extra>",
    ))
    apply_layout(fig_bar, "Mean Rights Deficit Score Across All Typologies", theme, 360)
    fig_bar.update_layout(xaxis_title="", yaxis_title="Mean Deficit Score (0–100)",
                           yaxis_range=[0, 90], showlegend=False)
    st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown("""
    <div class="insight-box">
        <strong>Rights Analysis:</strong> The Industrial Belt typology shows severe
        deficits across health and water access — consistent with the documented
        health burden in states like Jharkhand and Odisha around mining corridors.
        The Arid Region typology's dominant water-access deficit points to a
        <em>climate–rights nexus</em>: groundwater depletion driven by heat stress
        directly undermines Article 21 guarantees. The relatively stable Hill-state
        typology serves as a methodological reference, not an aspirational benchmark,
        given its limited development infrastructure.
    </div>
    """, unsafe_allow_html=True)