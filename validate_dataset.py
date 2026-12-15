import pandas as pd

# Load dataset
df = pd.read_csv("data/air_quality.csv")

print("1. Dataset Information")
print(df.info())

print("\n2. Missing Values")
print(df.isnull().sum())

print("\n3. Duplicate Records")
print("Duplicates:", df.duplicated().sum())

print("\n4. Invalid AQI Values")
print("AQI below 0:", (df["aqi"] < 0).sum())
print("AQI above 500:", (df["aqi"] > 500).sum())

print("\n5. Invalid Dates")
dates = pd.to_datetime(df["date"], errors="coerce")
print("Invalid dates:", dates.isna().sum())

print("\n6. Dataset Summary")
print(df.describe())

print("\nDataset validation completed!")
