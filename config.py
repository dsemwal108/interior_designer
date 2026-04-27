import os
from dotenv import load_dotenv

load_dotenv()

GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

ROOM_TYPES = [
    "Living Room", "Bedroom", "Master Bedroom", "Kitchen",
    "Dining Room", "Home Office", "Studio Apartment", "Kids Room",
]
STYLES = [
    "Modern", "Minimalist", "Scandinavian", "Traditional",
    "Industrial", "Bohemian", "Contemporary", "Rustic", "Mid-Century Modern",
]
BUDGETS = [
    "Under $1,000", "$1,000 – $5,000", "$5,000 – $15,000",
    "$15,000 – $30,000", "Above $30,000",
]
