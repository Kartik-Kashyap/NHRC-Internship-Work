"""
utils/chart_utils.py
====================
Shared Plotly theme helpers and colour palettes.
All charts use the same token system so swapping light ↔ dark
requires only changing THEME_MODE.
"""

import streamlit as st

import plotly.graph_objects as go
import plotly.express as px

# ── Colour palettes ──────────────────────────────────────────────────────────
PALETTE_RISK    = ["#2ecc71", "#f1c40f", "#e67e22", "#e74c3c"]   # Low→Critical
PALETTE_RIGHTS  = ["#3498db", "#9b59b6", "#e74c3c", "#f39c12", "#1abc9c"]
PALETTE_MULTI   = px.colors.qualitative.Set2
PALETTE_SEQ_RED = px.colors.sequential.Reds
PALETTE_SEQ_BLU = px.colors.sequential.Blues
PALETTE_DIV     = px.colors.diverging.RdYlGn_r   # reversed: green=good

# ── Academic dark theme layout defaults ─────────────────────────────────────
DARK_BG   = "#0d1117"
DARK_CARD = "#161b22"
DARK_LINE = "#30363d"
DARK_TEXT = "#e6edf3"
DARK_SUB  = "#8b949e"

LIGHT_BG   = "#f5f7fa"
LIGHT_CARD = "#ffffff"
LIGHT_LINE = "#d0d7de"
LIGHT_TEXT = "#1c2128"
LIGHT_SUB  = "#57606a"

ACCENT_TEAL    = "#2dd4bf"
ACCENT_AMBER   = "#fbbf24"
ACCENT_CRIMSON = "#f43f5e"
ACCENT_INDIGO  = "#818cf8"


def get_layout(title: str, theme: str = "dark", height: int = 420) -> dict:
    """Return a consistent Plotly layout dict."""
    bg   = DARK_BG   if theme == "dark" else LIGHT_BG
    card = DARK_CARD  if theme == "dark" else LIGHT_CARD
    line = DARK_LINE  if theme == "dark" else LIGHT_LINE
    text = DARK_TEXT  if theme == "dark" else LIGHT_TEXT
    sub  = DARK_SUB   if theme == "dark" else LIGHT_SUB

    return dict(
        title=dict(text=title, font=dict(size=15, color=text, family="Georgia, serif"),
                   x=0.03, xanchor="left"),
        paper_bgcolor=bg,
        plot_bgcolor=card,
        font=dict(color=text, family="'Source Sans 3', sans-serif", size=12),
        height=height,
        margin=dict(l=50, r=30, t=55, b=50),
        xaxis=dict(gridcolor=line, linecolor=line, showgrid=True, zeroline=False),
        yaxis=dict(gridcolor=line, linecolor=line, showgrid=True, zeroline=False),
        legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor=line, borderwidth=1,
                    font=dict(size=11, color=sub)),
        hoverlabel=dict(bgcolor=card, bordercolor=line,
                        font=dict(color=text, size=12)),
    )


# def apply_layout(fig: go.Figure, title: str, theme: str = "dark",
#                  height: int = 420) -> go.Figure:
#     fig.update_layout(**get_layout(title, theme, height))
#     return fig

# def apply_layout(fig: go.Figure, title: str, theme: str = "dark",
#                  height: int = 420) -> go.Figure:
#     """Applies themes and globally configures safe high-res PNG image downloading."""
#     # 1. Apply the layout configuration safely to the layout subsystem
#     fig.update_layout(**get_layout(title, theme, height))
    
#     # 2. Attach operational configurations directly to the figure data core.
#     # This instructs Streamlit's rendering layer to handle image export 
#     # natively via the server-side graphic pipeline without client-side CSS errors.
#     fig._config = {
#         'toImageButtonOptions': {
#             'format': 'png',
#             'filename': 'ecohealth_observatory_snapshot',
#             'height': 600,
#             'width': 1000,
#             'scale': 2  # Doubles pixels for crisp, print-ready quality
#         }
#     }
    
#     return fig


# import streamlit as st

# # 💥 ADD THIS SINGLE LINE AT THE VERY BOTTOM OF THE FILE 💥
# st.elements.utils.get_to_image_button_options = lambda: {'format': 'png', 'scale': 2}



def apply_layout(fig: go.Figure, title: str, theme: str = "dark",
                 height: int = 420) -> go.Figure:
    """Applies global themes safely to the layout subsystem."""
    fig.update_layout(**get_layout(title, theme, height))
    return fig


# ── 💥 THE EASY GLOBAL FIX: MONKEY-PATCH STREAMLIT'S RENDERER 💥 ──
# We intercept st.plotly_chart dynamically. Whenever any file calls st.plotly_chart,
# this wrapper injects high-res PNG download configuration arguments on the fly, 
# completely bypassing global CSS restrictions and browser snapshot blocks.

_orig_plotly_chart = st.plotly_chart

def _patched_plotly_chart(*args, **kwargs):
    # Setup our high-resolution, reliable export parameters
    export_config = {
        'toImageButtonOptions': {
            'format': 'png',
            'filename': 'ecohealth_observatory_snapshot',
            'height': 600,
            'width': 1000,
            'scale': 2  # Sharp high-DPI print-ready images
        }
    }
    
    # Merge or inject the config safely into Streamlit's native call parameters
    if 'config' in kwargs and kwargs['config']:
        kwargs['config'].update(export_config['toImageButtonOptions'])
    else:
        kwargs['config'] = export_config

    return _orig_plotly_chart(*args, **kwargs)

# Hot-swap the function globally across the app process context
st.plotly_chart = _patched_plotly_chart