"""
pages/p3_disease_map.py
=======================
Section 3 – Zoonotic Disease Emergence Risk Map
Bubble scatter (lat/lon proxy) + ranked bar of ZDERI.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.chart_utils import apply_layout, PALETTE_SEQ_RED


RISK_COLORS = {
    "Low":       "#2ecc71",
    "Moderate":  "#f1c40f",
    "High":      "#e67e22",
    "Very High": "#e74c3c",
}


def render(data: dict, theme: str):
    df: pd.DataFrame = data["disease_risk"]

    st.markdown("""
    <div class="section-header">
        <span class="section-icon"></span>
        <div>
            <h2>Disease Emergence Risk Map <span class="badge">ZDERI</span></h2>
            <p class="section-desc">
                Zoonotic Disease Emergence Risk Index (ZDERI) — a composite of EHVI,
                wildlife-interface exposure, and healthcare access deficit.
                <br><em>ZDERI = 0.45·EHVI + 0.30·Wildlife Interface + 0.25·Healthcare Deficit</em>
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── KPIs ─────────────────────────────────────────────────────────────────
    very_high = (df["Risk_Category"] == "Very High").sum()
    high_c    = (df["Risk_Category"] == "High").sum()
    mean_zderi = df["ZDERI"].mean()
    top_state  = df.sort_values("ZDERI", ascending=False).iloc[0]["State"]

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""<div class="kpi-card kpi-red">
            <div class="kpi-val">{very_high}</div>
            <div class="kpi-lbl">Very High Risk States</div></div>""",
            unsafe_allow_html=True)
    with c2:
        st.markdown(f"""<div class="kpi-card kpi-amber">
            <div class="kpi-val">{high_c}</div>
            <div class="kpi-lbl">High Risk States</div></div>""",
            unsafe_allow_html=True)
    with c3:
        st.markdown(f"""<div class="kpi-card kpi-teal">
            <div class="kpi-val">{mean_zderi:.1f}</div>
            <div class="kpi-lbl">National Mean ZDERI</div></div>""",
            unsafe_allow_html=True)
    with c4:
        st.markdown(f"""<div class="kpi-card kpi-purple">
            <div class="kpi-val kpi-sm">{top_state}</div>
            <div class="kpi-lbl">Highest Emergence Risk</div></div>""",
            unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Bubble map (scatter on India approx coords) ──────────────────────────
    fig_map = go.Figure()

    for risk_cat, color in RISK_COLORS.items():
        subset = df[df["Risk_Category"] == risk_cat]
        if subset.empty:
            continue
        fig_map.add_trace(go.Scattergeo(
            lat=subset["Lat"],
            lon=subset["Lon"],
            mode="markers+text",
            name=risk_cat,
            marker=dict(
                size=subset["ZDERI"] / 2.5,
                color=color,
                opacity=0.78,
                line=dict(width=1, color="white"),
            ),
            text=subset["State"].str.split().str[0],
            textposition="top center",
            textfont=dict(size=9, color="white"),
            hovertemplate=(
                "<b>%{text}</b><br>"
                "ZDERI: %{customdata[0]:.1f}<br>"
                "Risk Category: " + risk_cat + "<extra></extra>"
            ),
            customdata=subset[["ZDERI"]].values,
        ))

    fig_map.update_geos(
        scope="asia",
        center=dict(lat=22, lon=80),
        projection_scale=5,
        showland=True,
        landcolor="#1a2332" if theme == "dark" else "#e8eff5",
        showocean=True,
        oceancolor="#0d1824" if theme == "dark" else "#cce0f0",
        showcountries=True,
        countrycolor="#30363d" if theme == "dark" else "#aab8c2",
        showcoastlines=True,
        coastlinecolor="#30363d" if theme == "dark" else "#aab8c2",
    )
    bg = "#0d1117" if theme == "dark" else "#f5f7fa"
    txt = "#e6edf3" if theme == "dark" else "#1c2128"
    fig_map.update_layout(
        title=dict(text="Hypothetical Zoonotic Disease Emergence Risk — India",
                   font=dict(size=15, color=txt, family="Georgia, serif"), x=0.03),
        paper_bgcolor=bg,
        geo_bgcolor=bg,
        height=520,
        margin=dict(l=10, r=10, t=55, b=10),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color=txt, size=11),
                    title=dict(text="Risk Category", font=dict(color=txt))),
    )
    st.plotly_chart(fig_map, use_container_width=True)

    # ── Ranked horizontal bar ────────────────────────────────────────────────
    df_sorted = df.sort_values("ZDERI")
    bar_colors = df_sorted["Risk_Category"].astype(object).map(RISK_COLORS).fillna("#888")

    fig_bar = go.Figure(go.Bar(
        x=df_sorted["ZDERI"], y=df_sorted["State"],
        orientation="h",
        marker=dict(color=bar_colors, line=dict(width=0)),
        text=df_sorted["ZDERI"].round(1),
        textposition="outside",
        hovertemplate="<b>%{y}</b><br>ZDERI: %{x:.1f}<extra></extra>",
    ))
    apply_layout(fig_bar, "ZDERI Ranking — All States", theme, 700)
    fig_bar.update_layout(xaxis_range=[0, 110], xaxis_title="ZDERI Score",
                           yaxis_title="", showlegend=False)
    st.plotly_chart(fig_bar, use_container_width=True)

    # ── Component breakdown scatter ──────────────────────────────────────────
    st.markdown("#### ZDERI Component Analysis")
    col_a, col_b = st.columns(2)

    with col_a:
        fig_s1 = px.scatter(
            df, x="Wildlife_Interface_Score", y="ZDERI",
            color="Risk_Category", color_discrete_map=RISK_COLORS,
            size="ZDERI", hover_name="State",
            labels={"Wildlife_Interface_Score": "Wildlife Interface Score",
                    "ZDERI": "ZDERI"},
            trendline="ols",
        )
        apply_layout(fig_s1, "Wildlife Interface vs. ZDERI", theme, 360)
        st.plotly_chart(fig_s1, use_container_width=True)

    with col_b:
        fig_s2 = px.scatter(
            df, x="Healthcare_Access_Deficit", y="ZDERI",
            color="Risk_Category", color_discrete_map=RISK_COLORS,
            size="ZDERI", hover_name="State",
            labels={"Healthcare_Access_Deficit": "Healthcare Access Deficit",
                    "ZDERI": "ZDERI"},
            trendline="ols",
        )
        apply_layout(fig_s2, "Healthcare Deficit vs. ZDERI", theme, 360)
        st.plotly_chart(fig_s2, use_container_width=True)

    st.markdown("""
    <div class="insight-box">
        <strong>Interpretation:</strong> States with dense human-wildlife interfaces
        (north-east India, central tribal belts) and simultaneous healthcare access
        deficits show the most acute emergence risk. Critically, these regions often
        lack early-warning surveillance infrastructure — creating a compound rights
        violation: environmental harm <em>and</em> the inability to respond to its
        biological consequences.
    </div>
    """, unsafe_allow_html=True)
