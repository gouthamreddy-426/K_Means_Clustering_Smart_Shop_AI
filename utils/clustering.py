from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


def perform_kmeans(df, n_clusters=4):

    features = [
        "Recency",
        "Frequency",
        "Monetary"
    ]

    scaler = StandardScaler()

    scaled_data = scaler.fit_transform(df[features])

    model = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10
    )

    clusters = model.fit_predict(scaled_data)

    df["Cluster"] = clusters

    return df, model