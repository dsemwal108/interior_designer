import streamlit as st

from views.components.color_palette import render_color_palette

# ── Guard: redirect if no design in session ───────────────────────────────────
if "design" not in st.session_state:
    st.switch_page("views/home_view.py")

design = st.session_state["design"]
layout_img = st.session_state["layout_img"]
room = st.session_state["room"]

# ── Page header ───────────────────────────────────────────────────────────────
st.title("🎨 Your Design")
st.markdown(
    f"**{room.room_type}** · {room.style} Style · {room.length} m × {room.width} m"
)
st.markdown("---")

if st.button("← Design Another Room"):
    st.switch_page("views/home_view.py")

st.markdown("---")

# ── Results layout ────────────────────────────────────────────────────────────
left, right = st.columns([1, 1], gap="large")

# ── Design Suggestions (left) ─────────────────────────────────────────────────
with left:
    st.subheader("📋 Design Suggestions")
    sug = design.suggestions

    if sug.overview:
        st.info(sug.overview)

    render_color_palette(sug.color_palette)

    if sug.lighting:
        st.markdown("**Lighting**")
        st.write(sug.lighting)

    if sug.furniture_recommendations:
        st.markdown("**Recommended Furniture**")
        for rec in sug.furniture_recommendations:
            st.write(f"• {rec}")

    if sug.mood_tips:
        st.markdown("**Mood & Ambiance**")
        st.write(sug.mood_tips)

    if sug.pro_tips:
        st.markdown("**Pro Tips**")
        for tip in sug.pro_tips:
            st.write(f"💡 {tip}")

# ── 2D Floor Plan (right) ─────────────────────────────────────────────────────
with right:
    st.subheader("🗺️ 2D Floor Plan")

    if not design.furniture_layout:
        st.warning("No furniture layout returned by the AI.")
    else:
        st.image(layout_img, use_column_width=True)

        st.download_button(
            label="⬇️  Download Floor Plan (PNG)",
            data=layout_img,
            file_name=f"{room.room_type.replace(' ', '_')}_floor_plan.png",
            mime="image/png",
        )

        with st.expander("Furniture placement details"):
            for item in design.furniture_layout:
                st.write(
                    f"**{item.name}** — "
                    f"{item.width} m × {item.height} m  "
                    f"@ ({item.x}, {item.y})"
                )
