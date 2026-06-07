"""
app.py
======
EcoHealth Risk Observatory — Main Streamlit Application
NHRC India Research Project
"Environmental Degradation and the Emergence of New Viral Diseases:
 Challenges to the Right to Health and Healthy Environment"

Run:  streamlit run app.py
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from data.synthetic_data import load_all
from views import p1_ehvi, p2_awareness, p3_disease_map
from views import p4_timeline, p5_rights, p6_insights, p7_correlation

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="EcoHealth Risk Observatory",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
    
)

# ── Global CSS ────────────────────────────────────────────────────────────────
DARK_CSS = """
:root {
    --bg:        #0d1117;
    --card:      #161b22;
    --border:    #30363d;
    --text:      #e6edf3;
    --sub:       #8b949e;
    --accent1:   #2dd4bf;
    --accent2:   #818cf8;
    --accent3:   #f43f5e;
    --accent4:   #fbbf24;
}
body, .stApp { background-color: var(--bg) !important; }
"""

LIGHT_CSS = """
:root {
    --bg:        #f5f7fa;
    --card:      #ffffff;
    --border:    #d0d7de;
    --text:      #1c2128;
    --sub:       #57606a;
    --accent1:   #0d9488;
    --accent2:   #6366f1;
    --accent3:   #e11d48;
    --accent4:   #d97706;
}
body, .stApp { background-color: var(--f5f7fa) !important; }
"""

COMMON_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Source+Sans+3:wght@300;400;600&family=JetBrains+Mono:wght@400&display=swap');

/* TO THIS (Targets only your dashboard layout containers): */
.obs-header, .section-header, .kpi-card, .insight-box, .stats-box, .expert-card, .quote-card, .nav-item { 
    box-sizing: border-box; 
}

/* ── Hide native multipage sidebar navigation navigation ── */
[data-testid="stSidebarNav"] {
    display: none !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: var(--card) !important;
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { color: var(--text) !important; }

/* ── Global typography ── */
h1, h2, h3, h4 {
    font-family: 'Playfair Display', Georgia, serif !important;
    color: var(--text) !important;
}
p, li, div, span, label {
    font-family: 'Source Sans 3', sans-serif !important;
    color: var(--text);
}
code { font-family: 'JetBrains Mono', monospace !important; font-size: 0.85em; }

/* ── Observatory header ── */
.obs-header {
    display: flex; align-items: center; gap: 18px;
    padding: 28px 32px 22px 32px;
    background: linear-gradient(135deg, var(--card) 0%, var(--bg) 100%);
    border-bottom: 1px solid var(--border);
    margin-bottom: 24px;
}
.obs-logo {
    font-size: 3.2rem;
    filter: drop-shadow(0 0 12px rgba(45,212,191,0.5));
}
.obs-title {
    font-family: 'Playfair Display', serif !important;
    font-size: 1.8rem !important;
    font-weight: 700;
    color: var(--accent1) !important;
    margin: 0 !important; line-height: 1.2;
}
.obs-subtitle {
    font-size: 0.88rem;
    color: var(--sub);
    margin: 4px 0 0 0;
    font-style: italic;
}
.obs-badge {
    display: inline-block;
    padding: 3px 10px;
    border: 1px solid var(--accent1);
    border-radius: 20px;
    font-size: 0.72rem;
    color: var(--accent1);
    letter-spacing: 0.05em;
    margin-top: 6px;
}

/* ── Section header ── */
.section-header {
    display: flex; align-items: flex-start; gap: 16px;
    margin: 8px 0 20px 0;
    padding-bottom: 14px;
    border-bottom: 1px solid var(--border);
}
.section-icon {
    font-size: 2.2rem;
    margin-top: 2px;
    filter: drop-shadow(0 0 8px rgba(45,212,191,0.3));
}
.section-header h2 {
    font-size: 1.45rem !important;
    margin: 0 0 4px 0 !important;
    font-weight: 700;
}
.section-desc {
    font-size: 0.88rem;
    color: var(--sub);
    margin: 0;
    line-height: 1.5;
}
.badge {
    display: inline-block;
    background: var(--accent1);
    color: #0d1117 !important;
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    vertical-align: middle;
    margin-left: 6px;
    font-family: 'JetBrains Mono', monospace !important;
}

/* ── KPI cards ── */
.kpi-card {
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 18px 16px 14px 16px;
    background: var(--card);
    text-align: center;
    margin-bottom: 8px;
    position: relative;
    overflow: hidden;
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
}
.kpi-red::before   { background: linear-gradient(90deg, #e74c3c, #f43f5e); }
.kpi-amber::before { background: linear-gradient(90deg, #f1c40f, #fbbf24); }
.kpi-teal::before  { background: linear-gradient(90deg, #2dd4bf, #06b6d4); }
.kpi-purple::before{ background: linear-gradient(90deg, #818cf8, #a78bfa); }

.kpi-val {
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    font-weight: 700;
    color: var(--text);
    line-height: 1;
    margin-bottom: 6px;
}
.kpi-sm { font-size: 1.1rem !important; line-height: 1.3 !important; }
.kpi-lbl {
    font-size: 0.78rem;
    color: var(--sub);
    letter-spacing: 0.04em;
    text-transform: uppercase;
}

/* ── Legend row ── */
.legend-row {
    display: flex; align-items: center; gap: 16px;
    font-size: 0.83rem; color: var(--sub);
    margin: 8px 0 4px 4px;
}
.leg-dot {
    display: inline-block;
    width: 12px; height: 12px;
    border-radius: 50%;
    margin-right: 4px;
}

/* ── Insight box ── */
.insight-box {
    background: var(--card);
    border: 1px solid var(--border);
    border-left: 4px solid var(--accent1);
    border-radius: 6px;
    padding: 14px 18px;
    margin: 18px 0 8px 0;
    font-size: 0.88rem;
    color: var(--sub);
    line-height: 1.6;
}
.insight-box strong { color: var(--text); }
.stats-box {
    background: var(--card);
    border: 1px solid var(--border);
    border-left: 4px solid var(--accent2);
    border-radius: 6px;
    padding: 14px 18px;
    margin: 18px 0 8px 0;
    font-size: 0.88rem;
    color: var(--sub);
    line-height: 1.8;
}
.stats-box code {
    background: var(--bg);
    padding: 1px 6px;
    border-radius: 3px;
    color: var(--accent1);
}

/* ── Expert card ── */
.expert-card {
    display: flex; align-items: flex-start; gap: 14px;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 18px 20px;
    margin-bottom: 16px;
}
.expert-avatar { font-size: 2.5rem; line-height: 1; }
.expert-name   { font-family: 'Playfair Display', serif; font-size: 1.1rem; font-weight: 700; }
.expert-title  { font-size: 0.85rem; color: var(--sub); margin: 2px 0; }
.expert-inst   { font-size: 0.83rem; color: var(--sub); font-weight: 600; }
.expert-spec   { font-size: 0.78rem; color: var(--sub); margin-top: 4px; }

/* ── Quote card ── */
.quote-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 22px 24px 18px 24px;
}
.quote-meta {
    display: flex; align-items: center; gap: 12px;
    margin-bottom: 14px;
}
.quote-avatar  { font-size: 1.8rem; }
.quote-expert  { font-family: 'Playfair Display', serif; font-size: 1rem; font-weight: 700; }
.quote-sep     { color: var(--border); margin: 0 6px; }
.quote-theme   { font-size: 0.82rem; color: var(--sub); font-style: italic; }
.quote-text {
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 1.02rem;
    color: var(--text);
    line-height: 1.75;
    border-left: none;
    margin: 0 0 14px 0;
    padding: 0;
    font-style: italic;
}
.quote-tags    { display: flex; flex-wrap: wrap; gap: 6px; }
.tag {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.75rem;
    letter-spacing: 0.03em;
    font-weight: 600;
}

/* ── Sidebar nav ── */
.nav-item {
    display: flex; align-items: center; gap: 10px;
    padding: 10px 14px;
    border-radius: 8px;
    margin: 3px 0;
    cursor: pointer;
    font-size: 0.88rem;
    transition: background 0.15s;
    color: var(--text) !important;
}
.nav-item:hover { background: var(--border); }
.nav-item.active {
    background: linear-gradient(90deg, rgba(45,212,191,0.15), transparent);
    border-left: 3px solid var(--accent1);
    color: var(--accent1) !important;
}

/* ── Footer ── */
.obs-footer {
    margin-top: 48px;
    padding: 20px 32px;
    border-top: 1px solid var(--border);
    font-size: 0.78rem;
    color: var(--sub);
    text-align: center;
}

/* ── Hide default Streamlit elements ── */
/* Commenting these out so the toolbar, settings, and deploy buttons stay visible during development:

#MainMenu, footer { visibility: hidden; }
.stDeployButton { display: none; }
[data-testid="stToolbar"] { display: none; } 

*/
"""


def inject_css(theme: str):
    base = DARK_CSS if theme == "Dark" else LIGHT_CSS
    st.markdown(f"<style>{base}{COMMON_CSS}</style>", unsafe_allow_html=True)


# ── Sidebar ───────────────────────────────────────────────────────────────────
def render_sidebar() -> tuple[str, str]:
    with st.sidebar:
        st.markdown("""
        <div style="padding: 18px 4px 8px 4px;">
            <div style="font-size:2rem; text-align:center;">🌿</div>
            <div style="font-family:'Playfair Display',serif; font-size:1rem;
                        font-weight:700; text-align:center; color:var(--accent1);
                        margin: 6px 0 2px 0;">EcoHealth Risk</div>
            <div style="font-size:0.72rem; text-align:center; color:var(--sub);
                        letter-spacing:0.08em;">OBSERVATORY</div>
            <hr style="border-color:var(--border); margin: 14px 0;">
        </div>
        """, unsafe_allow_html=True)

        theme = st.radio("Theme", ["Dark", "Light"], horizontal=True, index=0)
        st.markdown("<hr style='border-color:var(--border);'>", unsafe_allow_html=True)

        st.markdown("<div style='font-size:0.72rem; color:var(--sub); letter-spacing:0.06em; padding:0 4px 6px;'>NAVIGATION</div>",
                    unsafe_allow_html=True)

        pages = [
            ("🌡️", "EHVI Index",        "Environmental vulnerability scores"),
            ("🧠", "Awareness Deficit",  "EAD survey analysis"),
            ("🦠", "Disease Risk Map",   "Zoonotic emergence risk"),
            ("📈", "Timeline",           "Temporal trend analysis"),
            ("⚖️", "Rights Impact",      "Human rights deficit panel"),
            # ("💬", "Expert Insights",    "Interview quotes & themes"),
            ("📊", "Correlation Study",  "Statistical analysis"),
        ]

        selection = st.radio(
            "Section",
            [p[1] for p in pages],
            label_visibility="collapsed",
        )

        st.markdown("<hr style='border-color:var(--border);'>", unsafe_allow_html=True)
        st.markdown("""
        <div style="font-size:0.74rem; color:var(--sub); line-height:1.6; padding:0 4px;">
            <strong style="color:var(--text);">Research Project</strong><br>
            NHRC India · Environmental Degradation
            & Viral Disease Emergence<br><br>
            <strong style="color:var(--text);">Framework</strong><br>
            Art. 21 Constitution of India ·
            ICESCR Art. 12 · One Health
        </div>
        """, unsafe_allow_html=True)

    return selection, theme


# ── Observatory header ────────────────────────────────────────────────────────
def render_header():
    st.markdown("""
    <div class="obs-header">
        <div class="obs-logo">🌿</div>
        <div>
            <h1 class="obs-title">EcoHealth Risk Observatory</h1>
            <p class="obs-subtitle">
                Environmental Degradation &amp; Viral Disease Emergence —
                Challenges to the Right to Health &amp; Healthy Environment
            </p>
            <span class="obs-badge">NHRC India · Exploratory Research Dashboard · Synthetic Demo Data</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── Main ──────────────────────────────────────────────────────────────────────
@st.cache_data(show_spinner="Loading observatory data…")
def get_data():
    return load_all()


def main():
    selection, theme = render_sidebar()
    inject_css(theme)
    render_header()

    data = get_data()
    t = "dark" if theme == "Dark" else "light"

    dispatch = {
        "EHVI Index":        p1_ehvi.render,
        "Awareness Deficit": p2_awareness.render,
        "Disease Risk Map":  p3_disease_map.render,
        "Timeline":          p4_timeline.render,
        "Rights Impact":     p5_rights.render,
        "Expert Insights":   p6_insights.render,
        "Correlation Study": p7_correlation.render,
    }

    if selection in dispatch:
        dispatch[selection](data, t)
    else:
        st.error(f"Unknown section: {selection}")

    # ── Footer ────────────────────────────────────────────────────────────────
    st.markdown("""
    <div class="obs-footer">
        EcoHealth Risk Observatory · NHRC India Research Prototype ·
        All data is synthetic and generated for illustrative purposes only ·
        Not intended as a definitive epidemiological or legal instrument ·
        Framework: Art. 21 Constitution of India · ICESCR Art. 12 · One Health Approach
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
