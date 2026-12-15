import pandas as pd

# Load dataset
df = pd.read_csv("data/air_quality.csv")

# Select two cities
city1 = "Chennai"
city2 = "Delhi"

# Filter city data
data1 = df[df["city"] == city1]
data2 = df[df["city"] == city2]

# Calculate average AQI
avg1 = data1["aqi"].mean()
avg2 = data2["aqi"].mean()

print("CITY AIR QUALITY COMPARISON")
print("---------------------------")

print(f"{city1} Average AQI: {avg1:.2f}")
print(f"{city2} Average AQI: {avg2:.2f}")

print("\nComparison Result:")

if avg1 < avg2:
    print(f"{city1} has better air quality than {city2}.")
elif avg2 < avg1:
    print(f"{city2} has better air quality than {city1}.")
else:
    print("Both cities have equal average AQI.")

# Save comparison
comparison = pd.DataFrame({
    "city": [city1, city2],
    "average_aqi": [round(avg1, 2), round(avg2, 2)]
})

comparison.to_csv("data/city_comparison.csv", index=False)

print("\nComparison saved in data/city_comparison.csv")
