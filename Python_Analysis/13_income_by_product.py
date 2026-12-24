import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("../Dataset/aerofit_treadmill.csv")

# Calculate average income by product
income_data = df.groupby("Product")["Income"].mean().reindex(
    ["KP281", "KP481", "KP781"]
)

# Create bar chart
plt.figure(figsize=(8, 5))
sns.barplot(x=income_data.index, y=income_data.values)

plt.title("Average Customer Income by Product")
plt.xlabel("Treadmill Product")
plt.ylabel("Average Income")

plt.tight_layout()
plt.savefig("income_by_product.png", dpi=300)
plt.show()
