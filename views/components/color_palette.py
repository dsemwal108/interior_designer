from typing import List

import streamlit as st


def render_color_palette(palette: List[str]) -> None:
    if not palette:
        return
    st.markdown("**Color Palette**")
    cols = st.columns(len(palette))
    for i, hex_color in enumerate(palette):
        valid = (
            hex_color
            if isinstance(hex_color, str)
            and hex_color.startswith("#")
            and len(hex_color) in (4, 7)
            else "#CCCCCC"
        )
        with cols[i]:
            st.markdown(
                f"<div style='background:{valid};height:40px;border-radius:6px;"
                f"border:1px solid #ccc'></div>",
                unsafe_allow_html=True,
            )
            st.caption(valid)
