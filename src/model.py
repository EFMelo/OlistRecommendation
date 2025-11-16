from pandas import DataFrame
from numpy import where, isin

class RecommendationModel:
    def __init__(
        self, 
        df: DataFrame,
        df_perc: DataFrame,
        customer_id: str,
        top_k: int
    ):
        self.__df = df
        self.__df_perc = df_perc
        self.__customer_id = customer_id
        self.__top_k = top_k

    def run(self) -> list:
        """
        Generate top-K product recommendations for the current customer
        based on weighted global, city-level, and category-level scores.

        Returns:
            ndarray: list of top-K recommended product IDs.
        """

        # Retrieve customer's city and categories from purchase history
        df_client = self.__df.loc[self.__df["customer_id"] == self.__customer_id].reset_index(drop=True)
        if df_client.empty:
            raise ValueError(f"Customer ID {self.__customer_id} not found in the dataset.")
        
        city = df_client["customer_city"][0]
        category = df_client["product_category"].unique()

        # Assign higher weights based on customer city and purchased categories, using 3 and 5 from the Fibonacci sequence as weighting factors
        self.__df_perc["city_weight"] = where(self.__df_perc["city"] == city, 3, 1)
        self.__df_perc["category_weight"] = where(
            (self.__df_perc["product_category"] != "unknown")
            & isin(self.__df_perc["product_category"], category),
            5, 1
        )
        
        # Calculate score, rank products in descending order and return top-K product IDs
        self.__df_perc["score"] = (
            self.__df_perc["category_weight"] * self.__df_perc["category_purchase_perc"]
            + self.__df_perc["city_weight"] * self.__df_perc["city_purchase_perc"]
            + self.__df_perc["global_purchase_perc"]
        )

        self.__df_perc = self.__df_perc.sort_values("score", ascending=False)

        return self.__df_perc.head(self.__top_k)["product_id"].values.tolist()