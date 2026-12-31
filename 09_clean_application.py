from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
clean = folder /"cleaned"
clean.mkdir(exist_ok=True)
apps= pd.read_csv(folder/"Application.csv")
duplicate = apps.duplicated()
students = pd.read_csv("cleaned/Student.csv")
drives= pd.read_csv("cleaned/Drive.csv")
apps = apps.drop_duplicates()
apps = apps[apps["student_id"].isin(students["student_id"])]
apps = apps[apps["drive_id"].isin(drives["drive_id"])]
apps.to_csv(clean/"Application.csv", index=False)   
print(len(apps))