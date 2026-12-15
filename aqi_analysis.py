import pandas as pd

# Load the dataset
df = pd.read_csv("data/air_quality.csv")

# Convert date column into date format
df["date"] = pd.to_datetime(df["date"])

# Define AQI categories
bins = [-1, 50, 100, 200, 300, 400, 500]

categories = [
    "Good",
    "Satisfactory",
    "Moderate",
    "Poor",
    "Very Poor",
    "Severe"
]

# Classify AQI values
df["aqi_category"] = pd.cut(
    df["aqi"],
    bins=bins,
    labels=categories
)

# Display sample records
print("AQI Category Results:")
print(df[["date", "city", "aqi", "aqi_category"]].head(10))

# Count records in each category
print("\nAQI Category Distribution:")
print(df["aqi_category"].value_counts().sort_index())

# Check for unclassified values
print("\nUnclassified AQI values:")
print(df["aqi_category"].isna().sum())
