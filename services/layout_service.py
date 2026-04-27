import io
from typing import List

import matplotlib.patches as patches
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt

from models.schemas import FurnitureItem, RoomInput

FURNITURE_COLORS = {
    "sofa": "#8B7355",
    "couch": "#8B7355",
    "bed": "#6B8E9F",
    "table": "#6B8B5E",
    "dining": "#6B8B5E",
    "chair": "#C8A97E",
    "desk": "#A0784B",
    "wardrobe": "#708090",
    "closet": "#708090",
    "tv": "#2F4F4F",
    "bookshelf": "#A0522D",
    "bookcase": "#A0522D",
    "kitchen": "#E8955A",
    "sink": "#87CEEB",
    "bath": "#87CEEB",
    "shower": "#87CEEB",
    "toilet": "#B0C4DE",
    "nightstand": "#CD853F",
    "dresser": "#9B7653",
    "cabinet": "#7B6B4F",
    "lamp": "#DAA520",
    "plant": "#4A7A4A",
    "rug": "#CC8866",
    "coffee": "#A06040",
}


def _get_color(name: str) -> str:
    low = name.lower()
    for key, color in FURNITURE_COLORS.items():
        if key in low:
            return color
    return "#B0B0B0"


def generate_2d_layout(room: RoomInput, furniture_layout: List[FurnitureItem]) -> io.BytesIO:
    length = float(room.length)
    width = float(room.width)

    fig, ax = plt.subplots(figsize=(max(8, length * 1.4), max(7, width * 1.4)))
    fig.patch.set_facecolor("#FAFAFA")

    # Room floor
    ax.add_patch(
        patches.Rectangle(
            (0, 0), length, width,
            linewidth=3, edgecolor="#1A1A2E", facecolor="#F5F0E8", zorder=1,
        )
    )

    # Door (bottom-left wall, opens inward)
    door_w = 0.9
    door_x = 0.4
    ax.add_patch(
        patches.Rectangle(
            (door_x, -0.08), door_w, 0.08,
            linewidth=0, facecolor="#E74C3C", zorder=2,
        )
    )
    ax.add_patch(
        patches.Arc(
            (door_x, 0), door_w * 2, door_w * 2,
            angle=0, theta1=0, theta2=90,
            color="#E74C3C", linewidth=1.5, linestyle="--", zorder=2,
        )
    )
    ax.text(door_x + door_w / 2, -0.18, "Door", ha="center", va="top",
            fontsize=7, color="#E74C3C")

    # Window (top-center wall)
    win_w = 1.2
    win_x = (length - win_w) / 2
    ax.add_patch(
        patches.Rectangle(
            (win_x, width - 0.12), win_w, 0.12,
            linewidth=2, edgecolor="#3498DB", facecolor="#AED6F1", zorder=2,
        )
    )
    for offset in [win_w / 3, 2 * win_w / 3]:
        ax.plot([win_x + offset, win_x + offset],
                [width - 0.12, width], color="#3498DB", linewidth=1, zorder=3)
    ax.text(win_x + win_w / 2, width + 0.08, "Window", ha="center", va="bottom",
            fontsize=7, color="#3498DB")

    # Furniture items
    for item in furniture_layout:
        fx = max(0.0, min(float(item.x), length - float(item.width)))
        fy = max(0.0, min(float(item.y), width - float(item.height)))
        fw = float(item.width)
        fh = float(item.height)
        color = _get_color(item.name)

        ax.add_patch(
            patches.FancyBboxPatch(
                (fx, fy), fw, fh,
                boxstyle="round,pad=0.05",
                linewidth=1.5, edgecolor="#1A1A2E",
                facecolor=color, alpha=0.88, zorder=3,
            )
        )

        words = item.name.split()
        lines, cur = [], ""
        for w in words:
            test = (cur + " " + w).strip()
            if len(test) <= 14:
                cur = test
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)

        txt = ax.text(
            fx + fw / 2, fy + fh / 2, "\n".join(lines),
            ha="center", va="center",
            fontsize=max(5.5, min(8, fw * 3.5)),
            fontweight="bold", color="white",
            multialignment="center", zorder=4,
        )
        txt.set_path_effects([pe.withStroke(linewidth=1.5, foreground="#1A1A2E")])

        ax.text(
            fx + fw / 2, fy - 0.07,
            f"{fw:.1f}×{fh:.1f}m",
            ha="center", va="top", fontsize=6, color="#555555", zorder=4,
        )

    # Grid
    step = 0.5
    ax.set_xticks([round(i * step, 2) for i in range(int(length / step) + 2)])
    ax.set_yticks([round(i * step, 2) for i in range(int(width / step) + 2)])
    ax.grid(True, alpha=0.25, linestyle="--", color="gray", zorder=0)
    ax.tick_params(labelsize=8)
    ax.set_xlim(-0.5, length + 0.5)
    ax.set_ylim(-0.4, width + 0.5)
    ax.set_xlabel("Length (m)", fontsize=11)
    ax.set_ylabel("Width (m)", fontsize=11)
    ax.set_title(
        f"{room.room_type}  ·  {room.style} Style\n{length} m × {width} m floor plan",
        fontsize=13, fontweight="bold", pad=12, color="#1A1A2E",
    )
    ax.set_aspect("equal")

    # Dimension arrows
    ax.annotate("", xy=(length, -0.28), xytext=(0, -0.28),
                arrowprops=dict(arrowstyle="<->", color="#1A1A2E", lw=1.5))
    ax.text(length / 2, -0.34, f"{length} m", ha="center", va="top",
            fontsize=9, color="#1A1A2E")

    ax.annotate("", xy=(-0.35, width), xytext=(-0.35, 0),
                arrowprops=dict(arrowstyle="<->", color="#1A1A2E", lw=1.5))
    ax.text(-0.4, width / 2, f"{width} m", ha="right", va="center",
            fontsize=9, color="#1A1A2E", rotation=90)

    # Legend
    ax.legend(
        handles=[
            patches.Patch(facecolor="#F5F0E8", edgecolor="#1A1A2E", label="Floor"),
            patches.Patch(facecolor="#E74C3C", edgecolor="#E74C3C", label="Door"),
            patches.Patch(facecolor="#AED6F1", edgecolor="#3498DB", label="Window"),
            patches.Patch(facecolor="#B0B0B0", edgecolor="#1A1A2E", label="Furniture"),
        ],
        loc="upper right", fontsize=8, framealpha=0.9, edgecolor="#CCCCCC",
    )

    plt.tight_layout()
    buf = io.BytesIO()
    plt.savefig(buf, format="png", dpi=160, bbox_inches="tight")
    buf.seek(0)
    plt.close(fig)
    return buf
