from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
drive = pd.read_csv(folder/"Drive.csv", parse_dates=["drive_date"])

print(drive.head())
print(drive.info())
print(drive.describe())
print(len(drive))
print(drive["recruiter"].nunique())
print(drive.isnull().sum())
print(drive["recruiter"].value_counts())
print(drive["role_title"].value_counts())
print(drive.isnull().sum()) # checks missing values
print(drive.duplicated().sum()) # checks duplicates values
print(drive["drive_date"].min())
print(drive["drive_date"].max())