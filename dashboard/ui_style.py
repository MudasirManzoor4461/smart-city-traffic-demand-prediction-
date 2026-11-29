"""
ui_style.py
Modern UI layer for the Smart City Traffic dashboard.

Usage in app.py (after your existing CSS blocks):
    from ui_style import inject_modern_css
    inject_modern_css(theme)      # theme is "Light" or "Dark"

Nothing else in app.py has to change. These styles load last, so they
override the old CSS. Design idea: NYC taxi yellow + ink, Manrope font.
"""

import streamlit as st
import plotly.express as px

PALETTES = {
    "Light": {
        "bg": "#F3F4F7", "card": "#FFFFFF", "text": "#14171F",
        "muted": "#667085", "border": "#E2E5EB", "accent": "#F5B800",
        "soft": "#FFF6D6", "hero": "#14171F", "shadow": "rgba(20,23,31,.07)",
    },
    "Dark": {
        "bg": "#0C0F14", "card": "#151922", "text": "#EEF0F4",
        "muted": "#8B93A1", "border": "#252B36", "accent": "#FFC41F",
        "soft": "#2A2410", "hero": "#1B2030", "shadow": "rgba(0,0,0,.35)",
    },
}

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

.stApp, .stApp p, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp label,
.stApp button, .stApp input, .stApp textarea,
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stMetric"] {
    font-family: 'Manrope', system-ui, sans-serif;
}
.stApp, .stApp [data-testid="stAppViewContainer"] { background: var(--bg) !important; }
.main .block-container { max-width: 1400px; padding-top: 1.2rem; }

/* ---------- Headings ---------- */
.stApp h1 { font-size: 2rem; font-weight: 800 !important; }
.stApp h2 { font-size: 1.55rem; font-weight: 800 !important; margin-top: .4rem; }
.stApp h3 { font-size: 1.15rem; font-weight: 700 !important; }

/* ---------- Hero: ink panel with a taxi checker stripe ---------- */
.stApp .hero {
    background: var(--hero) !important;
    border: 0 !important;
    border-radius: 22px !important;
    padding: 34px 36px 30px !important;
    box-shadow: 0 14px 34px var(--shadow) !important;
}
.stApp .hero:before {
    content: ""; position: absolute; left: 0; right: 0; top: 0; height: 9px;
    background: repeating-conic-gradient(var(--accent) 0 25%, #14171F 0 50%) 0 0 / 18px 18px;
}
.stApp .hero:after { background: var(--accent) !important; opacity: .16 !important; }
.stApp .hero .hero-title {
    color: #FFFFFF !important; font-weight: 800 !important;
    font-size: clamp(24px, 3vw, 34px) !important; letter-spacing: -.5px;
}
.stApp .hero .hero-subtitle { color: #B8BFCC !important; font-size: 14px !important; }

/* ---------- Status pill ---------- */
.stApp .status-pill {
    background: var(--soft) !important; color: var(--text) !important;
    border: 1px solid var(--accent) !important; padding: 6px 14px !important;
}

/* ---------- Metric cards ---------- */
.stApp div[data-testid="stMetric"] {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    border-left: 5px solid var(--accent) !important;
    border-radius: 14px !important;
    padding: 18px 20px !important;
    box-shadow: 0 6px 20px var(--shadow) !important;
}
.stApp div[data-testid="stMetricValue"],
.stApp div[data-testid="stMetricValue"] * { font-size: 1.7rem !important; font-weight: 800 !important; }

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] { background: var(--card) !important; border-right: 1px solid var(--border); }
section[data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child { display: none; }
section[data-testid="stSidebar"] [data-testid="stRadio"] label {
    width: 100%; padding: 10px 14px !important; margin-bottom: 4px;
    border-radius: 12px !important; border: 1px solid transparent;
    transition: background .15s ease;
}
section[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background: var(--bg); }
section[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: var(--soft) !important; border-color: var(--accent);
    font-weight: 700;
}

/* ---------- Buttons ---------- */
.stApp .stButton > button, .stApp .stDownloadButton > button {
    border-radius: 12px !important; min-height: 44px; font-weight: 700;
    border: 1px solid var(--border) !important;
}
.stApp .stButton > button:hover { border-color: var(--accent) !important; color: var(--text) !important; }
.stApp .stButton > button[kind="primary"] {
    background: var(--accent) !important; border-color: var(--accent) !important;
    color: #14171F !important; box-shadow: 0 6px 16px rgba(245,184,0,.30);
}
.stApp .stButton > button[kind="primary"]:hover { filter: brightness(1.06); transform: translateY(-1px); }
.stApp .stButton > button[kind="primary"] * { color: #14171F !important; }

/* ---------- Inputs ---------- */
.stApp input:focus, .stApp textarea:focus { border-color: var(--accent) !important; box-shadow: 0 0 0 3px rgba(245,184,0,.25) !important; }
.stApp [data-baseweb="select"] > div { border-radius: 12px !important; }

/* ---------- Charts, tables, containers ---------- */
.stApp [data-testid="stPlotlyChart"] {
    border-radius: 16px !important; padding: 10px !important;
    box-shadow: 0 6px 20px var(--shadow);
}
.stApp [data-testid="stDataFrame"] { border-radius: 14px !important; }
.stApp [data-testid="stVerticalBlockBorderWrapper"] { border-radius: 16px !important; }
.stApp [data-testid="stAlert"] { border-radius: 14px !important; }

/* ---------- AI chat ---------- */
.stApp [data-testid="stChatMessage"] {
    border-radius: 18px !important; padding: 14px 18px !important;
    box-shadow: 0 4px 14px var(--shadow);
}
.stApp [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]),
.stApp [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    flex-direction: row-reverse; text-align: right;
    background: var(--soft) !important; border-color: var(--accent) !important;
    margin-left: 18%;
}
.stApp [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]),
.stApp [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
    margin-right: 12%;
}
.stApp [data-testid="stChatInput"] { border-radius: 999px !important; border: 1px solid var(--border) !important; box-shadow: 0 8px 24px var(--shadow); }
.stApp [data-testid="stChatInput"] > div { border-radius: 999px !important; }

footer { visibility: hidden; }
@media (prefers-reduced-motion: reduce) { .stApp * { transition: none !important; } }
@media (max-width: 768px) {
    .stApp .hero { padding: 26px 20px 22px !important; }
    .stApp [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) { margin-left: 4%; }
}
"""


def inject_modern_css(theme: str = "Light") -> None:
    p = PALETTES.get(theme, PALETTES["Light"])

    root = (
        ":root{"
        f"--bg:{p['bg']};--card:{p['card']};--text:{p['text']};"
        f"--muted:{p['muted']};--border:{p['border']};--accent:{p['accent']};"
        f"--soft:{p['soft']};--hero:{p['hero']};--shadow:{p['shadow']};"
        f"--input-bg:{p['card']};--sidebar:{p['card']};"
        "}"
    )
    st.markdown(f"<style>{root}{CSS}</style>", unsafe_allow_html=True)

    # Make every Plotly chart use the same taxi palette (no chart code changes)
    px.defaults.color_discrete_sequence = [
        "#F5B800", "#2F6FED", "#12B886", "#E8590C", "#7950F2", "#15AABF",
    ]
    px.defaults.color_continuous_scale = ["#FFE9A8", "#F5B800", "#B87400"]