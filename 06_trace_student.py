from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
offers= pd.read_csv(folder/"Offer.csv")
students = pd.read_csv(folder/"Student.csv")
drives = pd.read_csv(folder/"Drive.csv", parse_dates=["drive_date"])
apps = pd.read_csv(folder/"Application.csv")
students_id = "S00002"
student = students[students["student_id"]==students_id]
print(student)
applications = apps[apps["student_id"]==students_id]
print(len(applications))
result = pd.merge(applications, drives, how="left", on="drive_id")
print(result)
result = pd.merge(result, offers, how="left", on=["application_id"])
print(result[[
    "student_id", "application_id", "recruiter", "role_title", "decision", "joined_on"
]])
result.to_csv(folder/f"{students_id}_trace.csv", index=False)