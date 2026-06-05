import streamlit as st

st.title("💡 Business Insights")

if "clustered_data" not in st.session_state:
    st.warning("Run Customer Segmentation first.")
    st.stop()

df = st.session_state["clustered_data"]

cluster_summary = (
    df.groupby("Cluster")
    .agg({
        "Frequency": "mean",
        "Monetary": "mean",
        "Recency": "mean"
    })
)

st.subheader("Cluster Summary")

st.dataframe(cluster_summary)

st.subheader("Recommendations")

for cluster in cluster_summary.index:

    freq = cluster_summary.loc[cluster, "Frequency"]
    monetary = cluster_summary.loc[cluster, "Monetary"]
    recency = cluster_summary.loc[cluster, "Recency"]

    st.markdown(f"### Cluster {cluster}")

    if monetary > cluster_summary["Monetary"].mean():

        st.success(
            "Premium Customers → Offer premium memberships, VIP benefits and exclusive deals."
        )

    elif freq > cluster_summary["Frequency"].mean():

        st.info(
            "Loyal Customers → Provide loyalty rewards and referral bonuses."
        )

    elif recency > cluster_summary["Recency"].mean():

        st.warning(
            "Churn Risk Customers → Send discounts, coupons and re-engagement campaigns."
        )

    else:

        st.write(
            "Regular Customers → Encourage repeat purchases through personalized recommendations."
        )

st.subheader("Download Segmented Dataset")

csv = df.to_csv(index=False)

st.download_button(
    "Download CSV",
    data=csv,
    file_name="segmented_customers.csv",
    mime="text/csv"
)