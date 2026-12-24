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

# Create count plot
plt.figure(figsize=(8, 5))
sns.countplot(
    data=df,
    x="Product",
    hue="Gender",
    order=["KP281", "KP481", "KP781"]
)

plt.title("Customer Gender Distribution by Product")
plt.xlabel("Treadmill Product")
plt.ylabel("Number of Customers")
plt.legend(title="Gender")

plt.tight_layout()
plt.savefig(
    visualization_folder / "gender_distribution_by_product.png",
    dpi=300
)
plt.show()
