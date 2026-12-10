
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Load dataset
df = pd.read_csv("dataset/PS_20174392719_1491204439457_log.csv")

# Remove ID columns
df = df.drop(["nameOrig", "nameDest"], axis=1)

# Convert transaction type into numbers
df = pd.get_dummies(df, columns=["type"], drop_first=True)

# Separate input and output
x = df.drop("isFraud", axis=1)
y = df["isFraud"]

# Split data into training and testing
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42, stratify=y
)

# Train Logistic Regression
mod = LogisticRegression(max_iter=1000, class_weight="balanced")
mod.fit(x_train, y_train)

print("Model Training Completed!")

# Predict fraud
pred = mod.predict(x_test)

# Check accuracy
print("Accuracy:", accuracy_score(y_test, pred))

# Check precision, recall and F1-score
print(classification_report(y_test, pred))

# Check confusion matrix
print("Confusion Matrix:")
print(confusion_matrix(y_test, pred))