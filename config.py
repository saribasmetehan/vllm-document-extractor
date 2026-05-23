"""
OCR Service Config “
"""

import json
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")


MAX_FILE_SIZE_MB = int(os.getenv("MAX_FILE_SIZE_MB", "20"))
ALLOWED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg", ".webp", ".tiff", ".bmp"}


MAP_PATH = Path(__file__).parent / ".." / "ocr_extraction_map.json"
with open(MAP_PATH.resolve(), "r", encoding="utf-8") as f:
    EXTRACTION_MAP = json.load(f)["ocr_extraction_map"]
