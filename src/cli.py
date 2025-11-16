import argparse
import logging

from .run_recommendation_pipeline import run_recommendation_pipeline

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

def run_cli():
    """
    Command-line interface for generating recommendations and showing evaluation.
    """
    parser = argparse.ArgumentParser(description="Run Olist Recommendation Model")
    parser.add_argument("--customer_id", type=str, required=True)
    parser.add_argument("--top_k", type=int, default=5)
    args = parser.parse_args()

    try:
        run_recommendation_pipeline(
            customer_id=args.customer_id,
            top_k=args.top_k
        )
    except Exception as e:
        logger.error(f"Error occurred: {e}")