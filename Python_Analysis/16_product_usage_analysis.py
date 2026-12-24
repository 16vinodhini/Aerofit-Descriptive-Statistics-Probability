import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("../Dataset/aerofit_treadmill.csv")

# Calculate average weekly usage
usage_data = df.groupby("Product")["Usage"].mean().reindex(
    ["KP281", "KP481", "KP781"]
)

# Create bar chart
plt.figure(figsize=(8, 5))
sns.barplot(x=usage_data.index, y=usage_data.values)

plt.title("Average Weekly Usage by Product")
plt.xlabel("Treadmill Product")
plt.ylabel("Average Weekly Usage (Days)")

plt.tight_layout()
plt.savefig("product_usage_analysis.png", dpi=300)
plt.show()
