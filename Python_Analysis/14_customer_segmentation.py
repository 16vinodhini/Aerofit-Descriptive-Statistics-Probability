import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Load dataset
df = pd.read_csv("../Dataset/aerofit_treadmill.csv")

# Select customer features
features = ["Age", "Income", "Usage", "Fitness", "Miles"]

# Standardize data
scaler = StandardScaler()
scaled_data = scaler.fit_transform(df[features])

# Apply K-Means clustering
kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)
df["Customer_Segment"] = kmeans.fit_predict(scaled_data)

# Create visualization
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="Income",
    y="Miles",
    hue="Customer_Segment",
    palette="Set1",
    s=80
)

plt.title("Aerofit Customer Segmentation")
plt.xlabel("Customer Income")
plt.ylabel("Weekly Miles")
plt.tight_layout()

plt.savefig("customer_segmentation.png", dpi=300)
plt.show()
