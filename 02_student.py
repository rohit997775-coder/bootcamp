from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
student = pd.read_csv(folder/"student.csv")

print(student.head())
print(student.info())
print(student.describe())
print(len(student))
print(student["student_id"].nunique())
print(student.isnull().sum())
print(student["branch"].value_counts())
print(student["cohort"].value_counts())
print(student.isnull().sum()) # checks missing values
print(student.duplicated().sum()) # checks duplicates values