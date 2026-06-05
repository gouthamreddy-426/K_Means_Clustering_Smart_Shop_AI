import streamlit as st

from utils.visualization import (
    cluster_scatter,
    cluster_distribution,
    recency_analysis
)

st.title("📊 Cluster Visualizations")

if "clustered_data" not in st.session_state:
    st.warning("Run Customer Segmentation first.")
    st.stop()

df = st.session_state["clustered_data"]

st.subheader("Customer Segmentation Scatter Plot")

fig1 = cluster_scatter(df)

st.plotly_chart(
    fig1,
    use_container_width=True
)

st.subheader("Cluster Distribution")

fig2 = cluster_distribution(df)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.subheader("Recency Analysis")

fig3 = recency_analysis(df)

st.plotly_chart(
    fig3,
    use_container_width=True
)