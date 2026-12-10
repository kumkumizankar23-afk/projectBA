import pandas as pd

data = pd.read_csv("dataset/PS_20174392719_1491204439457_log.csv")

print("Transaction Types:")
print(data["type"].unique())

print("\nFraud Labels:")
print(data["isFraud"].unique())

print("\nNegative Amounts:")
print((data["amount"] < 0).sum())

print("\nValidation Completed!")