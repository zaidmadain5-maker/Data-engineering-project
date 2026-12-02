import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("data/cleaned/countries_cleaned.csv")

print("\n information")
print(df.info())

print("\ndata set shape")
print(df.shape)

print("\n missing values")
print(df.isnull().sum())

print("\n statistics")
print(df[["population", "area"]].describe())

print("\n region counts")
print(df["region"].value_counts())

print("\n data types")
print(df.dtypes)
plt.figure(figsize=(8, 5))

df["region"].value_counts().plot(kind="bar")

plt.title("Number of Countries/Territories by Region")
plt.xlabel("Region")
plt.ylabel("Number of Countries/Territories")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "data/visualizations/01_region_distribution.png"
)

plt.show()

plt.figure(figsize=(8, 5))

plt.hist(df["population"], bins=20)

plt.title("Population Distribution")
plt.xlabel("Population")
plt.ylabel("Number of Countries/Territories")
plt.tight_layout()

plt.savefig(
    "data/visualizations/02_population_distribution.png"
)

plt.show()

plt.figure(figsize=(8, 5))

plt.hist(df["area"], bins=20)

plt.title("Area Distribution")
plt.xlabel("Area (km²)")
plt.ylabel("Number of Countries/Territories")
plt.tight_layout()

plt.savefig(
    "data/visualizations/03_area_distribution.png"
)

plt.show()

plt.figure(figsize=(8, 5))

plt.scatter(
    df["area"],
    df["population"]
)

plt.title("Population vs Area")
plt.xlabel("Area (km²)")
plt.ylabel("Population")
plt.tight_layout()

plt.savefig(
    "data/visualizations/04_population_vs_area.png"
)

plt.show()
plt.figure(figsize=(8, 5))

sns.boxplot(
    x=df["population"]
)

plt.title("Population Boxplot")
plt.xlabel("Population")
plt.tight_layout()

plt.savefig(
    "data/visualizations/05_population_boxplot.png"
)

plt.show()


print("\n visuallizations created successfully ")
print("Five visualization files were saved in data/visualizations/")