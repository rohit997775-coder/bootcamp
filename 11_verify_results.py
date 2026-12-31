from pathlib import Path
import pandas as pd
students = pd.read_csv("cleaned/Student.csv")
drives= pd.read_csv("cleaned/Drive.csv")
offers= pd.read_csv("cleaned/Offer.csv")
apps = pd.read_csv("cleaned/Application.csv")
result = apps.merge(offers, on="application_id", how="left")
placed = result[result["offer_id"].notna()]["student_id"].nunique()
joined = result[result["offer_id"].notna() & result["joined_on"].notna()]["student_id"].nunique()
percentage = (placed / len(students))*100
print("Total Students:", len(students))
print("Students with Offers:", placed)
print("Students who Joined:", joined)
print("Placement Percentage:", percentage)
print("Total drives:", len(drives))
print("Total offers:", len(offers))
print("Total applications:", len(apps))
print("Total students with offers:", result[result["offer_id"].notna()]["student_id"].nunique())