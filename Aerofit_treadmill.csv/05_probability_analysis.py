import pandas as pd

df = pd.read_csv("aerofit_treadmill.csv")

# Q1. Probability of purchasing each product
print("Product Purchase Probability:")
print(df["Product"].value_counts(normalize=True))

# Q2. Probability of purchasing by gender
print("\nProduct Probability by Gender:")
print(pd.crosstab(
    df["Gender"],
    df["Product"],
    normalize="index"
))

# Q3. Probability of purchasing by marital status
print("\nProduct Probability by Marital Status:")
print(pd.crosstab(
    df["MaritalStatus"],
    df["Product"],
    normalize="index"
))

# Q4. Probability of a male customer buying KP781
male_customers = df[df["Gender"] == "Male"]

probability = (
    (male_customers["Product"] == "KP781").mean()
)

print("\nProbability of Male Customer Buying KP781:")
print(probability)

# Q5. Probability of a female customer buying KP281
female_customers = df[df["Gender"] == "Female"]

probability = (
    (female_customers["Product"] == "KP281").mean()
)

print("\nProbability of Female Customer Buying KP281:")
print(probability)
