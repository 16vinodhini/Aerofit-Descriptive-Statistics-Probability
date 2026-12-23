import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("aerofit_treadmill.csv")

# Q1. Product preference by gender
print("Product Preference by Gender:")
print(pd.crosstab(df["Gender"], df["Product"]))

# Q2. Product preference by marital status
print("\nProduct Preference by Marital Status:")
print(pd.crosstab(df["MaritalStatus"], df["Product"]))

# Q3. Product versus fitness
print("\nAverage Fitness by Product:")
print(df.groupby("Product")["Fitness"].mean())

# Q4. Product versus age
print("\nAverage Age by Product:")
print(df.groupby("Product")["Age"].mean())

# Q5. Product versus weekly mileage
print("\nAverage Miles by Product:")
print(df.groupby("Product")["Miles"].mean())

# Q6. Product versus gender chart
sns.countplot(data=df, x="Product", hue="Gender")
plt.title("Product Preference by Gender")
plt.show()

# Q7. Product versus fitness chart
sns.boxplot(data=df, x="Product", y="Fitness")
plt.title("Product vs Fitness Level")
plt.show()
