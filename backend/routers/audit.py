from fastapi import APIRouter, HTTPException
from models.schemas import AuditRequest, AuditResponse
from scraper.scraper import fetch_page_data
from services.schema_recommender import recommend_schema
from services.geo_scorer import compute_geo_score
import logging

router = APIRouter()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@router.post("/audit")
def audit_url(request: AuditRequest):
    try:
        page_data = fetch_page_data(str(request.url))
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        logger.error(f"Scraping failed for {request.url}: {e}")
        raise HTTPException(
            status_code=502,
            detail=f"Could not fetch or parse the page. Ensure the URL is publicly accessible. Error: {str(e)}",
        )

    schema_block = recommend_schema(page_data)
    geo_score, geo_signals, recommendations = compute_geo_score(page_data, schema_block)

    return AuditResponse(
        url=str(request.url),
        page_title=page_data["title"],
        meta_description=page_data["meta_description"],
        headings=page_data["headings"],
        images=page_data["images"],
        page_type=page_data["page_type"],
        geo_score=geo_score,
        geo_signals=geo_signals,
        recommended_schema=schema_block,
        recommendations=recommendations,
    )
