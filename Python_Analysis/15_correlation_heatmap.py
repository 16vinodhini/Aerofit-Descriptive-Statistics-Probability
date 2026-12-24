import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("../Dataset/aerofit_treadmill.csv")

# Select numerical columns
numeric_data = df[
    ["Age", "Education", "Usage", "Fitness", "Income", "Miles"]
]

# Calculate correlation
correlation = numeric_data.corr()

# Create heatmap
plt.figure(figsize=(9, 6))
sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Aerofit Customer Feature Correlation")
plt.tight_layout()
plt.savefig("correlation_heatmap.png", dpi=300)
plt.show()
