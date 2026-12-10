import pandas as pd

# Load data
df = pd.read_csv("dataset/PS_20174392719_1491204439457_log.csv")

# Select fraud transactions
fraud = df[df["isFraud"] == 1]

# Risk analysis
print("Total Fraud Transactions:", len(fraud))
print("Total Fraud Amount:", fraud["amount"].sum())
print("Average Fraud Amount:", fraud["amount"].mean())
print("Maximum Fraud Amount:", fraud["amount"].max())

# Fraud by transaction type
print("\nFraud by Transaction Type:")
print(fraud["type"].value_counts())

# High-value fraud
print("\nHigh-Value Fraud (Above 1 Lakh):",
      len(fraud[fraud["amount"] > 100000]))

print("\nRisk Analysis Completed!")