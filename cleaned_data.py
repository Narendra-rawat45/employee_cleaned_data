import pandas as pd 
import numpy as np
df = pd.read_csv("messy_dataset_1000_rows.csv")

df = df.drop_duplicates(subset="id")

df["name"] = df["name"].str.strip().str.title()

df["age"] = pd.to_numeric(df["age"], errors="coerce")
df["age"] = df["age"].fillna(df["age"].median())

df["city"] = df["city"].astype(str).str.strip().str.title()
df["city"] = df["city"].replace({"": np.nan, "none": np.nan})
df["city"] = df["city"].fillna("unknown")

def clean_salary(x):
    if pd.isna(x):
        return np.nan
    x = str(x).strip().lower()
    if "k" in x:
        return float(x.replace("k","")) * 1000
    return float(x)
df["salary"] = df["salary"].apply(clean_salary)
df["salary"] = df["salary"].fillna(df["salary"].median())

df["email"] = df["email"].astype(str).str.strip()
df["email"] = df["email"].str.replace("AT","@", regex=False)

email_pattern = r'^[\w\.-]+@[\w\.-]+\. \w+$'
df.loc[~df["email"].str.match(email_pattern), "email"]= np.nan

df["join_date"] = pd.to_datetime(df["join_date"], errors="coerce")

print(df.isnull().sum())
print(df.head())
print(df.info())
df.to_csv("cleaned_dataset.csv", index=False)