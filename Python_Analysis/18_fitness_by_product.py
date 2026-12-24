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

# Calculate average fitness level
fitness_data = df.groupby("Product")["Fitness"].mean().reindex(
    ["KP281", "KP481", "KP781"]
)

# Create bar chart
plt.figure(figsize=(8, 5))
sns.barplot(x=fitness_data.index, y=fitness_data.values)

plt.title("Average Customer Fitness Level by Product")
plt.xlabel("Treadmill Product")
plt.ylabel("Average Fitness Level")

plt.tight_layout()
plt.savefig(
    visualization_folder / "fitness_by_product.png",
    dpi=300
)
plt.show()
