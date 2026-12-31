from pathlib import Path
import pandas as pd
# identify the project folder
folder = Path(__file__).resolve().parent
clean = folder /"cleaned"
clean.mkdir(exist_ok=True)
offers= pd.read_csv(folder/"Offer.csv")
apps = pd.read_csv(folder/"Application.csv")
offers =offers.drop_duplicates()
offers = offers[offers["application_id"].isin(apps["application_id"])]
offers.to_csv(clean/"Offer.csv", index=False)
print(len(offers))