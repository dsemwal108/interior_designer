import json
import re

from groq import Groq

from config import GROQ_MODEL
from models.schemas import DesignOutput, DesignSuggestions, FurnitureItem, RoomInput

SYSTEM_PROMPT = """You are an expert interior designer with 20 years of experience.
When given room specifications, respond ONLY with a valid JSON object — no markdown fences,
no explanation text, just raw JSON. The schema is shown in each user message."""

USER_PROMPT_TEMPLATE = """Design a {room_type} with these specifications:
- Dimensions: {length}m (length) × {width}m (width)
- Style: {style}
- Budget: {budget}
- Furniture preferences: {furniture_prefs}
- Desired mood: {mood}
- Additional notes: {notes}

Return ONLY this JSON (replace placeholder values):
{{
  "design_suggestions": {{
    "overview": "2-3 sentence design overview",
    "color_palette": ["#hex1", "#hex2", "#hex3", "#hex4"],
    "lighting": "lighting recommendations",
    "furniture_recommendations": [
      "specific furniture piece 1 with material/color",
      "specific furniture piece 2 with material/color",
      "specific furniture piece 3 with material/color",
      "specific furniture piece 4 with material/color"
    ],
    "mood_tips": "how to achieve the desired mood",
    "pro_tips": [
      "actionable pro tip 1",
      "actionable pro tip 2",
      "actionable pro tip 3"
    ]
  }},
  "furniture_layout": [
    {{
      "name": "Furniture Name",
      "x": 0.5,
      "y": 0.5,
      "width": 2.0,
      "height": 1.0
    }}
  ]
}}

Rules for furniture_layout coordinates:
- (x, y) is the bottom-left corner of the furniture in meters from room origin
- width is along the X-axis, height is along the Y-axis
- ALL furniture MUST stay within: x + width <= {length} and y + height <= {width}
- Leave at least 0.8m walkway between furniture pieces and walls
- A door occupies x=[0.4, 1.3] on the bottom wall (y=0); keep that area clear
- A window is centred on the top wall; keep 0.5m clearance from it
- Include 4-8 furniture items appropriate for a {room_type}
"""


def _extract_json(text: str) -> dict:
    text = text.strip()
    text = re.sub(r"^```[a-z]*\n?", "", text)
    text = re.sub(r"\n?```$", "", text)
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group())
        raise


def generate_design(room: RoomInput, api_key: str) -> DesignOutput:
    client = Groq(api_key=api_key)

    prompt = USER_PROMPT_TEMPLATE.format(
        room_type=room.room_type,
        length=room.length,
        width=room.width,
        style=room.style,
        budget=room.budget,
        furniture_prefs=room.furniture_prefs or "No specific preferences",
        mood=room.mood or "Comfortable and functional",
        notes=room.notes or "None",
    )

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        max_tokens=2048,
        temperature=0.7,
    )

    raw = response.choices[0].message.content
    data = _extract_json(raw)

    sug_data = data.get("design_suggestions", {})
    suggestions = DesignSuggestions(
        overview=sug_data.get("overview", ""),
        color_palette=sug_data.get("color_palette", []),
        lighting=sug_data.get("lighting", ""),
        furniture_recommendations=sug_data.get("furniture_recommendations", []),
        mood_tips=sug_data.get("mood_tips", ""),
        pro_tips=sug_data.get("pro_tips", []),
    )

    furniture_layout = [
        FurnitureItem(
            name=str(item.get("name", "Item")),
            x=float(item.get("x", 0)),
            y=float(item.get("y", 0)),
            width=float(item.get("width", 1)),
            height=float(item.get("height", 1)),
        )
        for item in data.get("furniture_layout", [])
    ]

    return DesignOutput(suggestions=suggestions, furniture_layout=furniture_layout)
