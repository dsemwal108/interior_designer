import streamlit as st

from config import BUDGETS, ROOM_TYPES, STYLES
from models.schemas import RoomInput
from presenters.design_presenter import run_generation

# ── Page header ───────────────────────────────────────────────────────────────
st.title("🏠 AI-Powered Interior Designer")
st.markdown("*Fill in your room details and get an instant 2D floor plan + design recommendations.*")
st.markdown("---")

# ── Input form ────────────────────────────────────────────────────────────────
col_a, col_b = st.columns(2, gap="large")

with col_a:
    st.subheader("Room Details")
    room_type = st.selectbox("Room Type", ROOM_TYPES)

    dim1, dim2 = st.columns(2)
    with dim1:
        length = st.number_input("Length (m)", min_value=2.0, max_value=25.0, value=5.0, step=0.5)
    with dim2:
        width = st.number_input("Width (m)", min_value=2.0, max_value=25.0, value=4.0, step=0.5)

    style = st.selectbox("Design Style", STYLES)
    budget = st.select_slider("Budget", options=BUDGETS, value="$5,000 – $15,000")

with col_b:
    st.subheader("Preferences")
    furniture_prefs = st.text_area(
        "Furniture Preferences",
        placeholder="e.g. 'L-shaped sofa, large coffee table, wall-mounted TV unit, two armchairs'",
        height=110,
    )
    mood = st.text_area(
        "Mood & Atmosphere",
        placeholder="e.g. 'Warm and cosy, good reading nook, natural light, lots of plants'",
        height=80,
    )
    notes = st.text_input(
        "Additional Notes",
        placeholder="e.g. 'family with young kids', 'work from home', 'pet-friendly'",
    )

st.markdown("---")

# ── Generate button ───────────────────────────────────────────────────────────
if st.button("✨  Generate My Design", use_container_width=True):
    api_key = st.session_state.get("api_key", "")
    if not api_key:
        st.error("Please enter your Groq API key in the sidebar.")
        st.stop()

    room = RoomInput(
        room_type=room_type,
        length=length,
        width=width,
        style=style,
        budget=budget,
        furniture_prefs=furniture_prefs,
        mood=mood,
        notes=notes,
    )

    with st.spinner("LLaMA is designing your room — this takes a few seconds…"):
        success, error = run_generation(room, api_key)

    if success:
        st.switch_page("views/result_view.py")
    else:
        st.error(error)
