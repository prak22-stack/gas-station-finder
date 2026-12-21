"""API key, file paths and settings."""
import os
import sys

# Works both as .py and as .exe
if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "stations.db")

# OpenStreetMap search service: no account or key needed
API_URL = "https://nominatim.openstreetmap.org/search"
USER_AGENT = "StudentGasFinder/1.0 (university exam project)"
TIMEOUT = 10

# Province -> city (or district) -> search words
PROVINCES = {
    "Gyeonggi": {"Seongnam": "Seongnam", "Gwangju": "Gwangju, Gyeonggi",
                 "Suwon": "Suwon"},
    "Seoul": {"Gangnam": "Gangnam-gu, Seoul", "Songpa": "Songpa-gu, Seoul"},
    "Gangwon": {"Chuncheon": "Chuncheon", "Wonju": "Wonju"},
    "Busan": {"Haeundae": "Haeundae-gu, Busan"},
}
REGIONS = {city: words for cities in PROVINCES.values()
           for city, words in cities.items()}
FUELS = {"Gasoline": "B027", "Diesel": "D047", "LPG": "K015"}
