import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/air_quality.csv")
df["date"] = pd.to_datetime(df["date"])

city = "Chennai"
city_data = df[df["city"] == city].sort_values("date")

plt.figure(figsize=(12, 6))

# AQI category background bands
plt.axhspan(0, 50, color="green", alpha=0.15, label="Good")
plt.axhspan(50, 100, color="yellow", alpha=0.15, label="Satisfactory")
plt.axhspan(100, 200, color="orange", alpha=0.15, label="Moderate")
plt.axhspan(200, 300, color="red", alpha=0.12, label="Poor")
plt.axhspan(300, 400, color="purple", alpha=0.12, label="Very Poor")
plt.axhspan(400, 500, color="maroon", alpha=0.12, label="Severe")

# AQI trend line
plt.plot(
    city_data["date"],
    city_data["aqi"],
    color="black",
    marker="o",
    linewidth=2,
    label="AQI Trend"
)

plt.title(f"AQI Trend with Category Bands - {city}")
plt.xlabel("Date")
plt.ylabel("Air Quality Index (AQI)")

plt.ylim(0, 500)
plt.xticks(rotation=45)
plt.grid(axis="x", alpha=0.3)
plt.legend(loc="upper left", fontsize=8)
plt.tight_layout()

plt.savefig("data/aqi_trend.png")
plt.show()

print("AQI chart with category colour bands created!")
