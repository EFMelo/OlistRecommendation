import logging
from fastapi import APIRouter, status, HTTPException

from .run_recommendation_pipeline import run_recommendation_pipeline

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/recommend_product", status_code=status.HTTP_202_ACCEPTED)
def recommend_product(customer_id: str, top_k: int = 10):
    """
    Recommend products for a given customer.
    """

    try:
        metrics = run_recommendation_pipeline(
            customer_id=customer_id,
            top_k=top_k
        )
    except Exception as e:
        logger.error(f"Error occurred: {e}")
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

    return metrics