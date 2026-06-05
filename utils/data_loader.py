import pandas as pd


def load_data(uploaded_file):
    """
    Load CSV dataset
    """
    df = pd.read_csv(uploaded_file)
    return df