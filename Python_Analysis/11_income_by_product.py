import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("aerofit_treadmill.csv")

# Calculate average income
income = df.groupby("Product")["Income"].mean()

print("Average Income by Product:")
print(income.round(2))

# Create chart
plt.figure(figsize=(8, 5))

sns.barplot(
    x=income.index,
    y=income.values
)

plt.title("Average Customer Income by Product")
plt.xlabel("Treadmill Product")
plt.ylabel("Average Annual Income")

plt.tight_layout()

plt.savefig(
    "income_by_product.png",
    dpi=300
)

plt.show()
