import pandas as pd


def create_rfm(df):

    rfm = df.copy()

    rfm["Recency"] = rfm["Days_Since_Last_Purchase"]

    rfm["Frequency"] = rfm["Order_Count"]

    rfm["Monetary"] = rfm["Total_Spent"]

    return rfm[
        [
            "Customer_ID",
            "Recency",
            "Frequency",
            "Monetary"
        ]
    ]