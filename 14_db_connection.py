import pyodbc
import pandas as pd

# Read CSV files
students = pd.read_csv("cleaned/Student.csv")
drives = pd.read_csv("cleaned/Drive.csv")
applications = pd.read_csv("cleaned/Application.csv")
offers = pd.read_csv("cleaned/Offer.csv")


# Convert date columns into Python date objects
def convert_dates(df, columns):
    for col in columns:
        dates = pd.to_datetime(df[col], errors="coerce").dt.date
        df[col] = dates.astype(object).where(dates.notna(), None)
    return df


applications = convert_dates(
    applications,
    ["applied_on", "shortlisted_on", "interviewed_on"]
)

offers = convert_dates(
    offers,
    ["issued_on", "joined_on"]
)


# Replace remaining NaN values with None
def clean_data(df):
    return df.astype(object).where(pd.notna(df), None)


students = clean_data(students)
drives = clean_data(drives)
applications = clean_data(applications)
offers = clean_data(offers)


# Database connection
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost\\SQLEXPRESS;"
    "DATABASE=campuslinklab;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

cursor = conn.cursor()

print("Connection established successfully!")

# Enable bulk insertion
cursor.fast_executemany = True

try:

    # Insert Student records
    cursor.executemany(
        """
        INSERT INTO Student
        (student_id, branch, cohort)
        VALUES (?, ?, ?)
        """,
        students.values.tolist()
    )

    print("Student records inserted!")

    # Insert Drive records
    cursor.executemany(
        """
        INSERT INTO Drive
        (drive_id, recruiter, role_title, drive_date)
        VALUES (?, ?, ?, ?)
        """,
        drives.values.tolist()
    )

    print("Drive records inserted!")

    # Insert Application records
    cursor.executemany(
        """
        INSERT INTO Application
        (application_id, student_id, drive_id,
         applied_on, shortlisted_on, interviewed_on)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        applications.values.tolist()
    )

    print("Application records inserted!")

    # Insert Offer records
    cursor.executemany(
        """
        INSERT INTO Offer
        (offer_id, application_id, issued_on, decision, joined_on)
        VALUES (?, ?, ?, ?, ?)
        """,
        offers.values.tolist()
    )

    print("Offer records inserted!")

    # Save changes
    conn.commit()

    print("All records inserted successfully!")

except Exception as e:

    conn.rollback()
    print("Error:", e)

finally:

    cursor.close()
    conn.close()