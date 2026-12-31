from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
offers= pd.read_csv(folder/"Offer.csv")

# print(offers.head())
# print(offers.info())
# print(offers.describe())
print(len(offers))
print(offers["decision"].nunique())
print(offers["decision"].value_counts())
print(offers.isna().sum()) # check missing values
print(offers.duplicated().sum()) # check duplicates values
accepted = offers[offers["decision"]=="Accepted1"]
print(len(accepted))