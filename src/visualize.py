import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("data/cleaned/countries_cleaned.csv")


# =========================
# PROFILING
# =========================

print("\n===== DATASET INFORMATION =====")
print(df.info())

print("\n===== DATASET SHAPE =====")
print(df.shape)

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== SUMMARY STATISTICS =====")
print(df[["population", "area"]].describe())

print("\n===== REGION COUNTS =====")
print(df["region"].value_counts())

print("\n===== DATA TYPES =====")
print(df.dtypes)


# =========================
# VISUALIZATION 1
# Region Distribution
# =========================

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


# =========================
# VISUALIZATION 2
# Population Distribution
# =========================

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


# =========================
# VISUALIZATION 3
# Area Distribution
# =========================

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


# =========================
# VISUALIZATION 4
# Population vs Area
# =========================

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


# =========================
# VISUALIZATION 5
# Population Boxplot
# =========================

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


print("\n===== VISUALIZATIONS CREATED SUCCESSFULLY =====")
print("Five visualization files were saved in data/visualizations/")