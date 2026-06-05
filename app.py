import streamlit as st

st.set_page_config(
    page_title="ShopSmart AI",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 ShopSmart AI")
st.subheader("Customer Segmentation using RFM Analysis & K-Means Clustering")

st.markdown("""
### Project Overview

This platform helps businesses:

- Analyze customer purchase behavior
- Generate RFM Metrics
- Perform K-Means Clustering
- Identify customer segments
- Generate business recommendations

### Workflow

1. Upload Customer Dataset
2. Generate RFM Metrics
3. Perform Customer Segmentation
4. Visualize Clusters
5. View Business Insights
""")