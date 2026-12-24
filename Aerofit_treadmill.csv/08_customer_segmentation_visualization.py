import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Load dataset
df = pd.read_csv("aerofit_treadmill.csv")

# Select features
features = [
    "Age", "Education", "Usage",
    "Fitness", "Income", "Miles"
]

# Standardize
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[features])

# Apply K-Means
kmeans = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)

df["Customer_Segment"] = kmeans.fit_predict(X_scaled)

# Visualize customer segments
plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=df,
    x="Income",
    y="Miles",
    hue="Customer_Segment",
    palette="Set1",
    s=100
)

plt.title("Aerofit Customer Segmentation")
plt.xlabel("Annual Income")
plt.ylabel("Expected Weekly Miles")
plt.legend(title="Customer Segment")
plt.tight_layout()

plt.savefig(
    "customer_segmentation.png",
    dpi=300
)

plt.show()
