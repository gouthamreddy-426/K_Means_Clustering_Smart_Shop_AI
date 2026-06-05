import streamlit as st

from utils.rfm import create_rfm

st.title("📈 RFM Analysis")

if "data" not in st.session_state:
    st.warning("Upload dataset first.")
    st.stop()

df = st.session_state["data"]

rfm_df = create_rfm(df)

st.session_state["rfm"] = rfm_df

st.subheader("Generated RFM Table")

st.dataframe(rfm_df)

st.write("Total Customers:", len(rfm_df))