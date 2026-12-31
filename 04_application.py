from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
apps = pd.read_csv(folder/"Application.csv")

print(apps.head())
print(apps.info())
print(apps.describe())
print(len(apps))
print(apps["application_id"].nunique())
print(apps.isnull().sum())
print(apps["shortlisted_on"].value_counts())
print(apps["interviewed_on"].value_counts())
print(apps.isnull().sum()) # checks missing values
print(apps.duplicated().sum()) # checks duplicates values