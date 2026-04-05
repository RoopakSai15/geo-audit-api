from typing import Any, Dict, List, Optional
from pydantic import BaseModel, HttpUrl, Field


class AuditRequest(BaseModel):
    url: HttpUrl = Field(
        ...,
        description="The public webpage Url to audit",
        examples=["https://example.com"],
    )

    model_config = {
        "json_schema_extra": {"examples": [{"url": "https://www.bbc.com/news"}]}
    }


class GeoSignal(BaseModel):
    """A single GEO signal — either present (positive) or missing (negative)."""

    signal: str = Field(..., description="Name of the GEO signal.")
    status: str = Field(..., description="'present' | 'missing' | 'partial'")
    impact: str = Field(..., description="'high' | 'medium' | 'low'")
    detail: str = Field(..., description="Human-readable explanation of this signal.")


class AuditResponse(BaseModel):
    url: str = Field(..., description="The audited URL.")
    page_title: Optional[str] = Field(None, description="Content of the <title> tag.")
    meta_description: Optional[str] = Field(
        None, description="Content of the meta description tag."
    )
    headings: List[str] = Field(
        default_factory=list, description="H1–H3 headings found on the page."
    )
    images: List[str] = Field(
        default_factory=list, description="Image URLs detected on the page (up to 5)."
    )
    page_type: str = Field(
        ...,
        description="Inferred content type: article, product, organization, or webpage.",
    )
    geo_score: int = Field(
        ..., ge=0, le=100, description="GEO readiness score from 0 to 100."
    )
    geo_signals: List[GeoSignal] = Field(
        default_factory=list, description="Detailed breakdown of GEO signals."
    )
    recommended_schema: Dict[str, Any] = Field(
        ..., description="Recommended JSON-LD schema block for this page."
    )
    recommendations: List[str] = Field(
        default_factory=list, description="Actionable GEO improvement tips."
    )
