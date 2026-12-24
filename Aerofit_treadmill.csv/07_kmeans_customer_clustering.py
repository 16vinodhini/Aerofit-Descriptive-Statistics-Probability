import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# 1. Load dataset
df = pd.read_csv("aerofit_treadmill.csv")

# 2. Select numerical customer features
features = [
    "Age",
    "Education",
    "Usage",
    "Fitness",
    "Income",
    "Miles"
]

X = df[features].copy()

# 3. Standardize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 4. Find the best number of clusters
inertias = []
silhouette_scores = []

for k in range(2, 7):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)

    inertias.append(model.inertia_)
    silhouette_scores.append(
        silhouette_score(X_scaled, labels)
    )

# 5. Display evaluation results
results = pd.DataFrame({
    "Clusters": range(2, 7),
    "Inertia": inertias,
    "Silhouette Score": silhouette_scores
})

print(results)

# 6. Train final K-Means model
best_k = results.loc[
    results["Silhouette Score"].idxmax(),
    "Clusters"
]

best_k = int(best_k)

kmeans = KMeans(
    n_clusters=best_k,
    random_state=42,
    n_init=10
)

df["Customer_Segment"] = kmeans.fit_predict(X_scaled)

# 7. Customer segment profiles
segment_profiles = df.groupby(
    "Customer_Segment"
)[features].mean().round(2)

print("\nCustomer Segment Profiles:")
print(segment_profiles)

# 8. Product distribution by segment
print("\nProduct Distribution by Segment:")
print(pd.crosstab(
    df["Customer_Segment"],
    df["Product"]
))

# 9. Save results
df.to_csv("aerofit_customer_segments.csv", index=False)

print("\nCustomer segmentation completed!")
