
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent

file_path = project_folder / "dataset" / "PS_20174392719_1491204439457_log.csv"

data = pd.read_csv(file_path)

print("\nData Cleaning Process")

print("\nDuplicate Records:")
print(data.duplicated().sum())

print("\nMissing Values:")
print(data.isnull().sum())

print("\nColumn Data Types:")
print(data.dtypes)

print("\nDataset Size:")
print("Rows:", data.shape[0])
print("Columns:", data.shape[1])

print("\nNegative Transaction Amounts:")
print((data["amount"] < 0).sum())

print("\nData Quality Check Completed Successfully!")
