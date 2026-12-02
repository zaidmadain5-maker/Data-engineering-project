import pandas as pd
import json


with open("data/raw/countries_raw.json", "r", encoding="utf-8") as file:
    countries = json.load(file)


df = pd.DataFrame(countries)
print("\n raw data profiling ")

print("\nRaw data shape:")
print(df.shape)

print("\nRaw data types:")
print(df.dtypes)

print("\nRaw data missing values:")
print(df.isnull().sum())

print("\nRaw data summary:")
print(df.describe(include="all"))

df["country_name"] = df["names"].apply(lambda x: x["common"])

df["country_code"] = df["codes"].apply(lambda x: x["alpha_3"])

df["capital"] = df["capitals"].apply(
    lambda x: x[0]["name"] if len(x) > 0 else None
)

df["languages"] = df["languages"].apply(
    lambda x: ", ".join(
        [language["name"] for language in x]
    ) if len(x) > 0 else None
)

df["currencies"] = df["currencies"].apply(
    lambda x: ", ".join(
        [currency["name"] for currency in x]
    ) if len(x) > 0 else None
)

df["borders"] = df["borders"].apply(
    lambda x: ", ".join(x) if len(x) > 0 else None
)

df["area"] = df["area"].apply(
    lambda x: x["kilometers"] if isinstance(x, dict) else x
)
df = df[
    [
        "country_name",
        "country_code",
        "capital",
        "region",
        "subregion",
        "area",
        "population",
        "languages",
        "currencies",
        "borders",
        "government_type",
        "landlocked"
    ]
]
text_columns = [
    "country_code",
    "capital",
    "subregion",
    "languages",
    "currencies",
    "borders",
    "government_type"
]

df[text_columns] = df[text_columns].replace(r"^\s*$", None, regex=True)

df = df.drop_duplicates(subset=["country_name"])
# Check final data
print("\nFinal cleaned data:")
print(df.head())

print("\nFinal shape:")
print(df.shape)

print("\nFinal missing values:")
print(df.isnull().sum())

print("\nFinal data types:")
print(df.dtypes)

print("\nFinal summary statistics:")
print(df[["population", "area"]].describe())

print("\nFinal region counts:")
print(df["region"].value_counts())

# Save cleaned dataset
df.to_csv("data/cleaned/countries_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")