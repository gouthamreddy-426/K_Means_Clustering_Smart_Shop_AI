import streamlit as st

from utils.data_loader import load_data
from utils.preprocessing import clean_data

st.title("📂 Upload Dataset")

uploaded_file = st.file_uploader(
    "Upload Customer Dataset",
    type=["csv"]
)

if uploaded_file:

    df = load_data(uploaded_file)

    df = clean_data(df)

    st.session_state["data"] = df

    st.success("Dataset Uploaded Successfully")

    st.dataframe(df.head())

    st.write("Shape:", df.shape)