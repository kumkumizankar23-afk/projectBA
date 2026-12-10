
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Load data
df = pd.read_csv("dataset/PS_20174392719_1491204439457_log.csv")

# Prepare data
df = df.drop(["nameOrig", "nameDest"], axis=1)
df = pd.get_dummies(df, columns=["type"], drop_first=True)

x = df.drop("isFraud", axis=1)
y = df["isFraud"]

# Split data
xt, xv, yt, yv = train_test_split(
    x, y, test_size=0.2, random_state=42, stratify=y
)

# Balance training data
tr = xt.copy()
tr["y"] = yt

tr = pd.concat([
    tr[tr["y"] == 0].sample(100000, random_state=42),
    tr[tr["y"] == 1]
])

xt = tr.drop("y", axis=1)
yt = tr["y"]

# Train model
m = RandomForestClassifier(
    n_estimators=100, max_depth=12,
    class_weight="balanced", random_state=42, n_jobs=-1
)
m.fit(xt, yt)

print("Training Completed!")

# Predict results
p = m.predict(xv)

# Evaluate model
print("Accuracy:", accuracy_score(yv, p))
print(classification_report(yv, p))
print("Confusion Matrix:")
print(confusion_matrix(yv, p))
# Save model
import joblib

joblib.dump(m, "rf_model.pkl")
print("Model Saved!")
# Feature importance
imp = pd.Series(m.feature_importances_, index=xt.columns)

print("Important Features:")
print(imp.sort_values(ascending=False))

import matplotlib.pyplot as plt

imp.sort_values().plot(kind="barh", figsize=(9, 6))
plt.title("Random Forest Feature Importance")
plt.xlabel("Importance Score")
plt.tight_layout()
plt.savefig("feature_importance.png")
plt.show()