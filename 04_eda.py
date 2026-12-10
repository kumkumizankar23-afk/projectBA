
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

data = pd.read_csv("dataset/PS_20174392719_1491204439457_log.csv")

sns.set_theme(style="whitegrid")

# 1. Fraud vs Non-Fraud
plt.figure(figsize=(8, 5))
data["isFraud"].value_counts().sort_index().plot(
    kind="bar", color=["steelblue", "tomato"], edgecolor="black"
)
plt.title("Fraud vs Non-Fraud Transactions")
plt.xlabel("0 = Non-Fraud | 1 = Fraud")
plt.ylabel("Transaction Count")
plt.yscale("log")
plt.tight_layout()
plt.show()

# 2. Fraud by Transaction Type
plt.figure(figsize=(8, 5))
data.groupby("type")["isFraud"].sum().sort_values().plot(
    kind="bar", color="tomato", edgecolor="black"
)
plt.title("Fraud Transactions by Type")
plt.xlabel("Transaction Type")
plt.ylabel("Fraud Count")
plt.tight_layout()
plt.show()

# 3. Fraud Percentage by Type
fraud_rate = data.groupby("type")["isFraud"].mean() * 100

plt.figure(figsize=(8, 5))
fraud_rate.sort_values().plot(kind="bar", color="darkorange")
plt.title("Fraud Rate by Transaction Type")
plt.xlabel("Transaction Type")
plt.ylabel("Fraud Percentage")
plt.tight_layout()
plt.show()

# 4. Transaction Amount Distribution
amount = data["amount"]
limit = amount.quantile(0.99)

plt.figure(figsize=(9, 5))
plt.hist(amount[amount <= limit], bins=50, color="teal",
         edgecolor="white")
plt.title("Transaction Amount Distribution (Up to 99th Percentile)")
plt.xlabel("Transaction Amount")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# 5. Fraud Trends Over Time
fraud_trend = data.groupby("step")["isFraud"].mean() * 100

plt.figure(figsize=(10, 5))
plt.plot(fraud_trend.index, fraud_trend.values)
plt.title("Fraud Rate Over Time")
plt.xlabel("Time Step")
plt.ylabel("Fraud Percentage")
plt.tight_layout()
plt.show()

# 6. Fraud vs Non-Fraud Amount Comparison
normal = data[data["isFraud"] == 0]["amount"].sample(
    50000, random_state=42
)
fraud = data[data["isFraud"] == 1]["amount"]

plt.figure(figsize=(8, 5))
plt.boxplot(
    [np.log1p(normal), np.log1p(fraud)],
    tick_labels=["Non-Fraud", "Fraud"]
)
plt.title("Transaction Amount Comparison")
plt.ylabel("Log Transaction Amount")
plt.tight_layout()
plt.show()

print("All EDA Charts Completed Successfully!")
