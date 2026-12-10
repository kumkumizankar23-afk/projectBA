
# Project: Stripe Fraud Intelligence
# Task: Initial Dataset Inspection

import pandas as pd
from pathlib import Path

# Get the main project folder
project_folder = Path(__file__).resolve().parent

# Set the dataset file location
file_path = project_folder / "dataset" / "PS_20174392719_1491204439457_log.csv"

# Check if the dataset file exists
if not file_path.exists():
    print("Error: Dataset file not found.")
else:
    # Read the CSV dataset
    data = pd.read_csv(file_path)

    # Display the first five records
    print("\n--- First Five Records ---")
    print(data.head())

    # Display the number of rows and columns
    print("\n--- Dataset Size ---")
    print("Total Rows:", data.shape[0])
    print("Total Columns:", data.shape[1])

    # Display all column names
    print("\n--- Column Names ---")
    print(data.columns.tolist())

    # Check missing values
    print("\n--- Missing Values ---")
    print(data.isnull().sum())

    # Count fraud and non-fraud transactions
    print("\n--- Fraud Transaction Count ---")
    print(data["isFraud"].value_counts())
    print("Non-Fraud Transactions:", (data["isFraud"] == 0).sum()) 

    print("\nDataset inspection completed successfully!")