"""
Pydantic Schemas
~~~~~~~~~~~~~~~~
API request/response models.
"""

from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel, Field


# ── Classification (Stage 1) ────────────────────────────────

class ClassificationResult(BaseModel):
    """Document classification result."""
    document_type: str = Field(..., description="Category key in the extraction map")
    document_label: str = Field(..., description="Human-readable label")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score")
    reasoning: str = Field("", description="Classification reasoning")


# ── Extraction (Stage 2) ────────────────────────────────────

class ExtractionResult(BaseModel):
    """Field extraction result."""
    document_type: str
    document_label: str
    target_tables: list[str] = Field(default_factory=list)
    extracted_data: dict[str, Any] = Field(default_factory=dict)


# ── Full Pipeline ────────────────────────────────────────────

class OCRPipelineResponse(BaseModel):
    """Full response of the 2-stage pipeline."""
    success: bool = True
    classification: ClassificationResult
    extraction: ExtractionResult
    processing_time_seconds: float = Field(0.0, description="Total processing time in seconds")


class OCRErrorResponse(BaseModel):
    """Error response."""
    success: bool = False
    error: str
    detail: Optional[str] = None


# ── Classification-only endpoint schemas ─────────────────────

class ClassifyOnlyResponse(BaseModel):
    """Classification-only result."""
    success: bool = True
    classification: ClassificationResult
    available_fields: dict[str, Any] = Field(
        default_factory=dict,
        description="Fields that can be extracted for this document type"
    )
