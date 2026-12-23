import pandas as pd
import numpy as np

df = pd.read_csv("aerofit_treadmill.csv")

# Q1. Dataset dimensions
print("Dataset Shape:")
print(df.shape)

# Q2. First five records
print("\nFirst Five Records:")
print(df.head())

# Q3. Dataset information
print("\nDataset Information:")
df.info()

# Q4. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Q5. Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Q6. Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Q7. Unique values
print("\nUnique Values:")
print(df.nunique())
