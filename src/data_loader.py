import glob
from typing import Tuple
from pandas import DataFrame, read_csv
from sklearn.preprocessing import MinMaxScaler


class DataLoader:

    def __init__(self, directory_path: str):
        self.directory_path = directory_path

    def load_data(self) -> Tuple[DataFrame]:
        """
        Load data from CSV files in the specified directory.

        Returns:
            df (DataFrame): The main dataset.
            df_perc (DataFrame): The dataset with calculated purchase percentages.
        """

        files = glob.glob(self.directory_path + "/*.csv")

        final_dataset_file = [file for file in files if "final_dataset" in file][0]
        self.__df = read_csv(final_dataset_file)
        self.__df.rename(columns={"product_category_name_english": "product_category"}, inplace=True)
        self.__df["product_category"] = self.__df["product_category"].fillna("unknown")

        self.__get_percentages()

        return self.__df, self.__df_perc
    
    def __get_percentages(self):
        """
        Compute global, city-level, and category-level purchase percentages for each product. 

        Updates:
            self.__df_perc (DataFrame): DataFrame containing products with their purchase percentages.
        """

        # Global popularity: percentage of total sales for each product
        df_global_perc = self.__df["product_id"].value_counts().reset_index()
        df_global_perc["global_purchase_perc"] = df_global_perc["count"] / df_global_perc["count"].sum()
        df_global_perc.drop(["count"], axis=1, inplace=True)

        # City-level popularity: percentage of sales per product within each city
        df_perc_by_customer_city = self.__df.groupby(
            ["customer_city", "product_id"]
        ).size().rename("count").reset_index()
        df_perc_by_customer_city["city_purchase_perc"] = (
            df_perc_by_customer_city["count"] /
            df_perc_by_customer_city.groupby("customer_city")["count"].transform("sum")
        )
        df_perc_by_customer_city.drop(["count"], axis=1, inplace=True)

        # Category-level popularity: percentage of sales per product within each category
        df_perc_by_category = self.__df.groupby(
            ["product_category", "product_id"]
        ).size().rename("count").reset_index()
        df_perc_by_category["category_purchase_perc"] = (
            df_perc_by_category["count"] /
            df_perc_by_category.groupby("product_category")["count"].transform("sum")
        )
        df_perc_by_category.drop(["count"], axis=1, inplace=True)

        # Merge global, city, and category percentages
        df_perc = self.__df[["product_id", "customer_city", "product_category"]].drop_duplicates()
        df_perc = df_perc.merge(df_global_perc, how="left", on="product_id")
        df_perc = df_perc.merge(df_perc_by_customer_city, how="left", on=["product_id", "customer_city"])
        df_perc = df_perc.merge(df_perc_by_category, how="left", on=["product_id", "product_category"])

        columns = {
            "global_purchase_perc": [0, 0.3],
            "city_purchase_perc": [0.3, 0.6],
            "category_purchase_perc": [0.6, 1]
        }

        for item in columns.items():
            col = item[0]
            interval = tuple(item[1])
            df_perc[col] = df_perc[col].fillna(0)
            df_perc[col] = MinMaxScaler(interval).fit_transform(df_perc[[col]])

        self.__df_perc = df_perc.rename(columns={"customer_city": "city"})