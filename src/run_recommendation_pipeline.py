import logging
from json import dumps

from .data_loader import DataLoader
from .model import RecommendationModel
from .evaluate import Evaluation

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

def run_recommendation_pipeline(customer_id: str, top_k: int=10):
    """
    Run the recommendation pipeline for a specific customer.
    """

    logger.info("Loading data...")
    data_loader = DataLoader("data")
    df, df_perc = data_loader.load_data()

    logger.info(f"Running recommendation for customer_id={customer_id}")
    model = RecommendationModel(
        df=df,
        df_perc=df_perc,
        customer_id=customer_id,
        top_k=top_k
    )
    recommendation = model.run()

    logger.info("Evaluating recommendations...")
    evaluation = Evaluation(
        df=df,
        recommendation=recommendation,
        customer_id=customer_id
    )
    metrics = evaluation.run()

    logger.info("Pipeline completed. Evaluation metrics:")
    logger.info("\n" + dumps(metrics, indent=4))

    return metrics    