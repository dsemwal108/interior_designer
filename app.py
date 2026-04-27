import os

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ── Page config (must be first Streamlit call) ────────────────────────────────
st.set_page_config(
    page_title="AI Interior Designer",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .block-container { padding-top: 1.5rem; }
    h1 { color: #1A1A2E; }
    .stButton > button {
        background: #1A1A2E; color: white;
        border-radius: 8px; font-size: 1rem; padding: 0.5rem 1.5rem;
    }
    .stButton > button:hover { background: #16213E; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Shared sidebar (API key persisted across pages via session_state) ─────────
with st.sidebar:
    st.header("🔑 Configuration")
    api_key = st.text_input(
        "Groq API Key",
        type="password",
        value=st.session_state.get("api_key", os.getenv("GROQ_API_KEY", "")),
        help="Get yours at console.groq.com",
    )
    st.session_state["api_key"] = api_key
    st.caption("Your key is never stored — it's used only for this session.")
    st.markdown("---")
    st.markdown(
        "**How it works**\n\n"
        "1. Enter your room details\n"
        "2. LLaMA 3.1 (via Groq) generates design suggestions\n"
        "3. A 2D floor plan is drawn with Matplotlib\n"
        "4. Download the plan as PNG"
    )

# ── Routes ────────────────────────────────────────────────────────────────────
home = st.Page("views/home_view.py", title="Design Your Room", icon="🏠", default=True)
result = st.Page("views/result_view.py", title="Your Design", icon="🎨")

pg = st.navigation([home, result])
pg.run()
