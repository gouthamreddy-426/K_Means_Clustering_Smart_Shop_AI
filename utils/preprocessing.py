import pandas as pd


def clean_data(df):

    df = df.copy()

    df.drop_duplicates(inplace=True)

    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns

    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())

    return df