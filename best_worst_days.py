import pandas as pd

# Load dataset
df = pd.read_csv("data/air_quality.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Find best and worst days for each city
results = []

for city in df["city"].unique():

    city_data = df[df["city"] == city]

    best_day = city_data.loc[city_data["aqi"].idxmin()]
    worst_day = city_data.loc[city_data["aqi"].idxmax()]

    results.append({
        "city": city,
        "best_date": best_day["date"].date(),
        "best_aqi": best_day["aqi"],
        "worst_date": worst_day["date"].date(),
        "worst_aqi": worst_day["aqi"]
    })

# Convert results into DataFrame
result_df = pd.DataFrame(results)

print("Best and Worst Air Quality Days:")
print(result_df.to_string(index=False))

# Save results
result_df.to_csv("data/best_worst_days.csv", index=False)

print("\nResults saved in data/best_worst_days.csv")
