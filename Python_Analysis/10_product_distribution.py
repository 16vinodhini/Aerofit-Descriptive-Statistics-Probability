import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("aerofit_treadmill.csv")

# Count customers by product
product_counts = df["Product"].value_counts()

# Create chart
plt.figure(figsize=(8, 5))

sns.barplot(
    x=product_counts.index,
    y=product_counts.values
)

plt.title("Aerofit Product Distribution")
plt.xlabel("Treadmill Product")
plt.ylabel("Number of Customers")

for i, value in enumerate(product_counts.values):
    plt.text(i, value + 1, str(value), ha="center")

plt.tight_layout()

plt.savefig(
    "product_distribution.png",
    dpi=300
)

plt.show()
