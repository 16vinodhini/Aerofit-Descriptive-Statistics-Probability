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

# Create boxplot
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Product", y="Age",
            order=["KP281", "KP481", "KP781"])

plt.title("Customer Age Distribution by Product")
plt.xlabel("Treadmill Product")
plt.ylabel("Customer Age")

plt.tight_layout()
plt.savefig(
    visualization_folder / "age_distribution_by_product.png",
    dpi=300
)
plt.show()
