
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "aerofit_treadmill.csv"
visualization_folder = project_folder / "Visualizations"
visualization_folder.mkdir(exist_ok=True)

df = pd.read_csv(dataset_path)

income_data = df.groupby("Product")["Income"].mean().reindex(
    ["KP281", "KP481", "KP781"]
)

plt.figure(figsize=(8, 5))
sns.barplot(x=income_data.index, y=income_data.values)

plt.title("Average Customer Income by Product")
plt.xlabel("Treadmill Product")
plt.ylabel("Average Annual Income")

plt.tight_layout()
plt.savefig(visualization_folder / "income_by_product.png", dpi=300)
plt.show()
