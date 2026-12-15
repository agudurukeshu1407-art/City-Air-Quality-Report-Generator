import pandas as pd

# Load dataset
df = pd.read_csv("data/air_quality.csv")

# Convert date into datetime format
df["date"] = pd.to_datetime(df["date"])

# Extract week number
df["week"] = df["date"].dt.isocalendar().week

# Calculate weekly average AQI for each city
weekly_avg = (
    df.groupby(["city", "week"])["aqi"]
    .mean()
    .round(2)
    .reset_index()
)

# Display results
print("Weekly Average AQI for Each City:")
print(weekly_avg.to_string(index=False))

# Save results
weekly_avg.to_csv(
    "data/weekly_average.csv",
    index=False
)

print("\nWeekly analysis completed!")
print("Results saved in data/weekly_average.csv")
