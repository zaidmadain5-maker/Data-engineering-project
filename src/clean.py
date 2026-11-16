import pandas as pd
import json

# Load raw JSON data
with open("data/raw/countries_raw.json", "r", encoding="utf-8") as file:
    countries = json.load(file)

# Create DataFrame
df = pd.DataFrame(countries)

# Flatten country name
df["country_name"] = df["names"].apply(lambda x: x["common"])

# Flatten country code
df["country_code"] = df["codes"].apply(lambda x: x["alpha_3"])

# Flatten capital
df["capital"] = df["capitals"].apply(
    lambda x: x[0]["name"] if len(x) > 0 else None
)

# Flatten languages
df["languages"] = df["languages"].apply(
    lambda x: ", ".join(
        [language["name"] for language in x]
    ) if len(x) > 0 else None
)

# Flatten currencies
df["currencies"] = df["currencies"].apply(
    lambda x: ", ".join(
        [currency["name"] for currency in x]
    ) if len(x) > 0 else None
)

# Flatten borders
df["borders"] = df["borders"].apply(
    lambda x: ", ".join(x) if len(x) > 0 else None
)

# Flatten area
df["area"] = df["area"].apply(
    lambda x: x["kilometers"] if isinstance(x, dict) else x
)

# Remove columns that contain the original nested data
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

# Keep missing values as missing
# We do not invent capitals, currencies, languages, or borders.

# Convert empty text values to missing values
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

# Remove duplicate countries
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