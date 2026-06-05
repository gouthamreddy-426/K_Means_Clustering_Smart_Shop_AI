import streamlit as st

from utils.clustering import perform_kmeans

st.title("🤖 Customer Segmentation")

if "rfm" not in st.session_state:
    st.warning("Generate RFM analysis first.")
    st.stop()

rfm_df = st.session_state["rfm"]

clusters = st.slider(
    "Select Number of Clusters",
    min_value=2,
    max_value=8,
    value=4
)

if st.button("Run K-Means"):

    clustered_df, model = perform_kmeans(
        rfm_df,
        n_clusters=clusters
    )

    st.session_state["clustered_data"] = clustered_df

    st.success("Customer Segmentation Completed")

    st.dataframe(clustered_df.head())