from pandas import DataFrame


class Evaluation:

    def __init__(
        self,
        df: DataFrame,
        recommendation: list,
        customer_id: str
    ):
        self.__df = df
        self.__recommendation = recommendation
        self.__customer_id = customer_id
    
    def run(self) -> dict:
        """
        Compute precision@k and recall@k for a single customer based on the
        recommended products and the customer's historically purchased products.
        """

        # Get all products the customer has purchased and the products recommended to them
        true_products = set(
            self.__df.loc[self.__df["customer_id"] == self.__customer_id, "product_id"].unique()
        )
        rec_set = set(self.__recommendation)

        # Identify which recommended products were actually purchased by the customer (hits) and count them
        hits = true_products.intersection(rec_set)
        num_hits = len(hits)

        # Precision and recall based on how many relevant items were retrieved
        k , r = len(self.__recommendation), len(true_products)
        precision = num_hits / k if k > 0 else 0
        recall = num_hits / r if r > 0 else 0

        return {
            "precision@k": precision,
            "recall@k": recall,
            "num_hits": num_hits,
            "hits": list(hits),
            "relevant_items": list(true_products),
            "recommended_items": list(self.__recommendation)
        }