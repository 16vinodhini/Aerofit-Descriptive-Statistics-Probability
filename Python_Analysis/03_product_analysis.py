import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("aerofit_treadmill.csv")

# Q1. Product distribution
print("Product Distribution:")
print(df["Product"].value_counts())

# Q2. Average income by product
print("\nAverage Income by Product:")
print(df.groupby("Product")["Income"].mean())

# Q3. Average age by product
print("\nAverage Age by Product:")
print(df.groupby("Product")["Age"].mean())

# Q4. Average fitness by product
print("\nAverage Fitness by Product:")
print(df.groupby("Product")["Fitness"].mean())

# Q5. Average weekly usage by product
print("\nAverage Usage by Product:")
print(df.groupby("Product")["Usage"].mean())

# Q6. Product distribution chart
sns.countplot(data=df, x="Product")
plt.title("Treadmill Product Distribution")
plt.show()

# Q7. Product versus income
sns.boxplot(data=df, x="Product", y="Income")
plt.title("Product vs Customer Income")
plt.show()
