
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "aerofit_treadmill.csv"
visualization_folder = project_folder / "Visualizations"
visualization_folder.mkdir(exist_ok=True)

df = pd.read_csv(dataset_path)

features = ["Age", "Income", "Usage", "Fitness", "Miles"]

scaler = StandardScaler()
scaled_data = scaler.fit_transform(df[features])

kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)
df["Customer_Segment"] = kmeans.fit_predict(scaled_data)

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
plt.savefig(visualization_folder / "customer_segmentation.png", dpi=300)
plt.show()
