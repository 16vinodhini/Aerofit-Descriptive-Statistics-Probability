
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Set project paths
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "aerofit_treadmill.csv"
visualization_folder = project_folder / "Visualizations"

visualization_folder.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(dataset_path)

# Calculate product counts
product_counts = df["Product"].value_counts().reindex(
    ["KP281", "KP481", "KP781"]
)

# Create bar chart
plt.figure(figsize=(8, 5))
sns.barplot(x=product_counts.index, y=product_counts.values)

plt.title("Customer Distribution by Product")
plt.xlabel("Treadmill Product")
plt.ylabel("Number of Customers")

for i, value in enumerate(product_counts.values):
    plt.text(i, value + 1, str(value), ha="center")

plt.tight_layout()
plt.savefig(
    visualization_folder / "product_distribution.png",
    dpi=300
)
plt.show()
