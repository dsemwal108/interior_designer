import streamlit as st
from groq import AuthenticationError as GroqAuthError

from models.schemas import RoomInput
from services.groq_service import generate_design
from services.layout_service import generate_2d_layout


def run_generation(room: RoomInput, api_key: str) -> tuple[bool, str]:
    """
    Calls groq_service → layout_service, stores results in session_state.
    Returns (success, error_message).
    """
    try:
        design = generate_design(room, api_key)
        layout_img = generate_2d_layout(room, design.furniture_layout)

        st.session_state["design"] = design
        st.session_state["layout_img"] = layout_img
        st.session_state["room"] = room
        return True, ""

    except GroqAuthError:
        return False, "Invalid Groq API key. Please check it and try again."
    except Exception as exc:
        return False, f"Design generation failed: {exc}"
