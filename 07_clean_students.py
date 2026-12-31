from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
clean = folder /"cleaned"
clean.mkdir(exist_ok=True)
students = pd.read_csv(folder/"Student.csv")
before = students["branch"].copy()
# remove spaces and convert to uppercase
students["branch"] = students["branch"].str.replace(" ", "").str.upper()
#standardize student IDs to uppercase
students["student_id"] = students["student_id"].str.replace(" ", "").str.upper()
#branchwise student count
print(students["branch"].value_counts())
students.to_csv(clean/"Student.csv", index=False)