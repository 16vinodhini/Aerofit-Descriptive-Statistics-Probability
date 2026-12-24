import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("aerofit_treadmill.csv")

# Select numerical columns
features = [
    "Age",
    "Education",
    "Usage",
    "Fitness",
    "Income",
    "Miles"
]

# Calculate correlation
correlation = df[features].corr()

# Create heatmap
plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Aerofit Customer Correlation Heatmap")
plt.tight_layout()

plt.savefig(
    "customer_correlation_heatmap.png",
    dpi=300
)

plt.show()
