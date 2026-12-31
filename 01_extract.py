from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
student = pd.read_csv(folder/"student.csv")
# list of files 
files = [
    "Application.csv",
    "Drive.csv",
    "Offer.csv",
    "Student.csv",
]

for name in files:
    path = folder/name
    #read the csv file 
    table =pd.read_csv(path)
    print("File name:",name)
    print("Shape:", table.shape)
    print("columns:", table.columns.tolist())
    print("First 5 rows:")
    print(table.head())
    print(table.info())
    print(table.describe())
    print(table.tail())
    print(table.isnull().sum())
    print(table.sample(5))
