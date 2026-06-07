"""
pages/p2_awareness.py
=====================
Section 2 – Ecological Awareness Deficit (EAD) Analysis
Pie chart, violin/strip distribution, grouped bar.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.chart_utils import apply_layout, ACCENT_TEAL, ACCENT_AMBER, ACCENT_CRIMSON


CAT_COLORS = {
    "Aware":       "#2ecc71",
    "Semi-aware":  "#f1c40f",
    "Unconcerned": "#e74c3c",
}


def render(data: dict, theme: str):
    df: pd.DataFrame = data["awareness"]

    st.markdown("""
    <div class="section-header">
        <span class="section-icon"></span>
        <div>
            <h2>Awareness Deficit Analysis <span class="badge">EAD</span></h2>
            <p class="section-desc">
                Ecological Awareness Deficit (EAD = 100 − Awareness Score) across
                420 simulated survey respondents from five demographic groups.
                Categories: <em>Aware (≥65)</em> · <em>Semi-aware (40–64)</em> ·
                <em>Unconcerned (&lt;40)</em>.
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── KPIs ─────────────────────────────────────────────────────────────────
    aware_pct    = (df["Category"] == "Aware").mean() * 100
    semi_pct     = (df["Category"] == "Semi-aware").mean() * 100
    unconcerned  = (df["Category"] == "Unconcerned").mean() * 100
    mean_ead     = df["EAD"].mean()

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""<div class="kpi-card kpi-teal">
            <div class="kpi-val">{aware_pct:.0f}%</div>
            <div class="kpi-lbl">Ecologically Aware</div></div>""",
            unsafe_allow_html=True)
    with c2:
        st.markdown(f"""<div class="kpi-card kpi-amber">
            <div class="kpi-val">{semi_pct:.0f}%</div>
            <div class="kpi-lbl">Semi-aware</div></div>""",
            unsafe_allow_html=True)
    with c3:
        st.markdown(f"""<div class="kpi-card kpi-red">
            <div class="kpi-val">{unconcerned:.0f}%</div>
            <div class="kpi-lbl">Unconcerned</div></div>""",
            unsafe_allow_html=True)
    with c4:
        st.markdown(f"""<div class="kpi-card kpi-purple">
            <div class="kpi-val">{mean_ead:.1f}</div>
            <div class="kpi-lbl">Mean EAD Score</div></div>""",
            unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    left, right = st.columns([1, 1])

    # ── Donut / Pie chart ────────────────────────────────────────────────────
    with left:
        cat_counts = df["Category"].value_counts()
        fig_pie = go.Figure(go.Pie(
            labels=cat_counts.index.tolist(),
            values=cat_counts.values.tolist(),
            hole=0.52,
            marker=dict(colors=[CAT_COLORS[c] for c in cat_counts.index],
                        line=dict(color="#0d1117", width=2)),
            textinfo="percent+label",
            textfont=dict(size=13),
            hovertemplate="<b>%{label}</b><br>n = %{value} (%{percent})<extra></extra>",
        ))
        apply_layout(fig_pie, "Overall Awareness Distribution (n=420)", theme, 370)
        fig_pie.update_layout(showlegend=False,
                               annotations=[dict(text="EAD", x=0.5, y=0.5,
                                                  font_size=18, showarrow=False)])
        st.plotly_chart(fig_pie, use_container_width=True)

    # ── Grouped bar by demographic ───────────────────────────────────────────
    with right:
        grp = (df.groupby(["Group", "Category"])
                 .size().reset_index(name="Count"))
        totals = df.groupby("Group").size().reset_index(name="Total")
        grp = grp.merge(totals, on="Group")
        grp["Pct"] = (grp["Count"] / grp["Total"] * 100).round(1)

        groups = df["Group"].unique().tolist()
        cats   = ["Aware", "Semi-aware", "Unconcerned"]

        fig_grp = go.Figure()
        for cat in cats:
            sub = grp[grp["Category"] == cat]
            fig_grp.add_trace(go.Bar(
                name=cat, x=sub["Group"], y=sub["Pct"],
                marker_color=CAT_COLORS[cat],
                text=sub["Pct"].astype(str) + "%",
                textposition="outside",
                hovertemplate=f"<b>{cat}</b><br>%{{x}}: %{{y:.1f}}%<extra></extra>",
            ))

        apply_layout(fig_grp, "Awareness Category by Demographic Group", theme, 370)
        fig_grp.update_layout(
            barmode="group",
            xaxis_tickangle=-25,
            yaxis_title="% of Group",
            legend=dict(orientation="h", y=1.12, x=0),
        )
        st.plotly_chart(fig_grp, use_container_width=True)

    # ── Box plot of EAD by group ─────────────────────────────────────────────
    fig_box = px.box(
        df, x="Group", y="EAD", color="Category",
        color_discrete_map=CAT_COLORS,
        points="outliers",
        labels={"EAD": "Awareness Deficit Score (EAD)", "Group": ""},
        hover_data=["Awareness_Score"],
    )
    apply_layout(fig_box, "EAD Score Distribution by Demographic Group", theme, 400)
    fig_box.update_layout(xaxis_tickangle=-20,
                           legend=dict(orientation="h", y=1.1))
    st.plotly_chart(fig_box, use_container_width=True)

    st.markdown("""
    <div class="insight-box">
        <strong>Finding:</strong> Healthcare workers showed the highest mean awareness
        (μ ≈ 70), while agricultural workers and rural communities displayed the largest
        awareness deficits (EAD > 60 in many cases). This asymmetry is academically
        significant: those most directly affected by environmental degradation often lack
        the informational resources to connect ecological change to their health outcomes —
        a structural dimension of the right-to-health deficit.
    </div>
    """, unsafe_allow_html=True)
