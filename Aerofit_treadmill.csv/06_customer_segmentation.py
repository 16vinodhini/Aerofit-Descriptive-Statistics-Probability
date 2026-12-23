import pandas as pd

df = pd.read_csv("aerofit_treadmill.csv")

# Q1. Customer profile by product
print("Customer Profile:")
print(df.groupby("Product").agg({
    "Age": "mean",
    "Income": "mean",
    "Fitness": "mean",
    "Usage": "mean",
    "Miles": "mean"
}).round(2))

# Q2. Customer segments by income
print("\nAverage Income by Product:")
print(df.groupby("Product")["Income"].mean())

# Q3. Customer segments by fitness
print("\nFitness Levels by Product:")
print(df.groupby("Product")["Fitness"].mean())

# Q4. Customer segments by age
print("\nAge Groups by Product:")
print(df.groupby("Product")["Age"].mean())

# Q5. Correlation analysis
print("\nCorrelation Matrix:")
print(df.select_dtypes(include="number").corr())

# Q6. Customer count by product
print("\nCustomer Count:")
print(df["Product"].value_counts())
