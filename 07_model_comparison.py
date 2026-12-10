import pandas as pd

# Model results in percentage
df = pd.DataFrame({
    "Metric": ["Accuracy", "Precision", "Recall", "F1-score"],
    "Logistic Regression": [96.13, 3, 92, 6],
    "Random Forest": [98.91, 11, 99, 19]
})

print("Model Comparison")
print(df)