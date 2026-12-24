import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("../Dataset/aerofit_treadmill.csv")

# Count customers by product
product_counts = df["Product"].value_counts().reindex(
    ["KP281", "KP481", "KP781"]
)

# Create bar chart
plt.figure(figsize=(8, 5))
sns.barplot(
    x=product_counts.index,
    y=product_counts.values
)

plt.title("Customer Distribution by Product")
plt.xlabel("Treadmill Product")
plt.ylabel("Number of Customers")

# Display customer counts
for i, value in enumerate(product_counts.values):
    plt.text(i, value + 1, str(value), ha="center")

plt.tight_layout()
plt.savefig("product_distribution.png", dpi=300)
plt.show()
