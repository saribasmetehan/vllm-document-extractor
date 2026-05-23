"""
OCR Service — 2-Stage Document Processing
  1. Document classification (Gemini)
  2. Field extraction (Gemini)
"""

from pathlib import Path

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from config import EXTRACTION_MAP, ALLOWED_EXTENSIONS
import gemini_client

app = FastAPI(title="KOBİ AI — OCR Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Extension -> MIME type mapping
MIME_TYPES = {
    ".pdf": "application/pdf",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".tiff": "image/tiff",
    ".bmp": "image/bmp",
}


def get_mime_type(filename):
    ext = Path(filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(400, f"Unsupported file type: {ext}")
    return MIME_TYPES.get(ext, "application/octet-stream")


# ── Endpoints ──────────────────────────────────────────


@app.get("/health")
def health():
    return {"status": "ok", "document_types": len(EXTRACTION_MAP)}


@app.get("/document-types")
def document_types():
    """List supported document types."""
    result = []
    for key, val in EXTRACTION_MAP.items():
        result.append({"key": key, "label": val["label"]})
    return result


@app.post("/classify")
async def classify(file: UploadFile = File(...)):
    """Stage 1: Classify the document."""
    mime_type = get_mime_type(file.filename)
    file_bytes = await file.read()

    try:
        result = gemini_client.classify(file_bytes, mime_type)
        return {"success": True, "classification": result}
    except Exception as e:
        raise HTTPException(500, str(e))


@app.post("/extract")
async def extract(file: UploadFile = File(...)):
    """Full pipeline: Classify -> Extract fields."""
    mime_type = get_mime_type(file.filename)
    file_bytes = await file.read()

    try:
        result = gemini_client.process(file_bytes, mime_type)
        return {"success": True, **result}
    except Exception as e:
        raise HTTPException(500, str(e))


@app.post("/extract/{document_type}")
async def extract_with_type(document_type: str, file: UploadFile = File(...)):
    """Stage 2: Extract fields of a document with a known type."""
    if document_type not in EXTRACTION_MAP:
        raise HTTPException(400, f"Invalid document type: {document_type}")

    mime_type = get_mime_type(file.filename)
    file_bytes = await file.read()

    try:
        result = gemini_client.extract(file_bytes, mime_type, document_type)
        return {"success": True, "extraction": result}
    except Exception as e:
        raise HTTPException(500, str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True)
