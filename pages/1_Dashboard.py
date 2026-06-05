import streamlit as st
import pandas as pd

st.title("📊 Dashboard")

if "data" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["data"]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Customers", len(df))
col2.metric("Total Revenue", f"₹{df['Total_Spent'].sum():,.0f}")
col3.metric("Average Order Count", round(df["Order_Count"].mean(), 2))
col4.metric("Average Return Rate", round(df["Return_Rate"].mean(), 2))

st.subheader("Dataset Preview")
st.dataframe(df.head())