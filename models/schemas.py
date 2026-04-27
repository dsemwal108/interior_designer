from dataclasses import dataclass, field
from typing import List


@dataclass
class RoomInput:
    room_type: str
    length: float
    width: float
    style: str
    budget: str
    furniture_prefs: str = ""
    mood: str = ""
    notes: str = ""


@dataclass
class FurnitureItem:
    name: str
    x: float
    y: float
    width: float
    height: float


@dataclass
class DesignSuggestions:
    overview: str = ""
    color_palette: List[str] = field(default_factory=list)
    lighting: str = ""
    furniture_recommendations: List[str] = field(default_factory=list)
    mood_tips: str = ""
    pro_tips: List[str] = field(default_factory=list)


@dataclass
class DesignOutput:
    suggestions: DesignSuggestions
    furniture_layout: List[FurnitureItem]
