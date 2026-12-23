import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("aerofit_treadmill.csv")

# Q1. Gender distribution
print("Gender Distribution:")
print(df["Gender"].value_counts())

# Q2. Age distribution
print("\nAge Distribution:")
print(df["Age"].describe())

# Q3. Marital status distribution
print("\nMarital Status:")
print(df["MaritalStatus"].value_counts())

# Q4. Education distribution
print("\nEducation Distribution:")
print(df["Education"].value_counts())

# Q5. Average income
print("\nAverage Customer Income:")
print(df["Income"].mean())

# Q6. Age distribution chart
sns.histplot(data=df, x="Age", kde=True)
plt.title("Customer Age Distribution")
plt.show()

# Q7. Income distribution chart
sns.histplot(data=df, x="Income", kde=True)
plt.title("Customer Income Distribution")
plt.show()
