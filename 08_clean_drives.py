from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
clean = folder /"cleaned"
clean.mkdir(exist_ok=True)
drives = pd.read_csv(folder/"Drive.csv")
drives["recruiter"] = drives["recruiter"].str.replace(" ", "").str.upper()
drives["role_title"] = drives["role_title"].str.replace(" ", "").str.upper()
drives["drive_date"]= pd.to_datetime(drives["drive_date"], format="%Y-%m-%d", errors="coerce")
before = drives["drive_id"].copy()

drives.to_csv(clean/"Drive.csv", index=False , date_format="%Y-%m-%d")
print("Before Cleaning:", len(before), "After Cleaning:", len(drives))
print("Unique Recruiters:", drives["recruiter"].nunique())