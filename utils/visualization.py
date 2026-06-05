import plotly.express as px


def cluster_scatter(df):

    fig = px.scatter(
        df,
        x="Frequency",
        y="Monetary",
        color="Cluster",
        size="Monetary",
        hover_data=["Customer_ID"],
        title="Customer Segmentation"
    )

    return fig


def cluster_distribution(df):

    fig = px.pie(
        df,
        names="Cluster",
        title="Cluster Distribution"
    )

    return fig


def recency_analysis(df):

    fig = px.bar(
        df.groupby("Cluster")["Recency"]
        .mean()
        .reset_index(),
        x="Cluster",
        y="Recency",
        title="Average Recency by Cluster"
    )

    return fig