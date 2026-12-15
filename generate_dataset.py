import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

cities = {
    "Chennai": 90,
    "Bengaluru": 70,
    "Delhi": 220,
    "Mumbai": 120,
    "Hyderabad": 100
}

start_date = date(2026, 1, 1)
output_folder = Path("data")
output_folder.mkdir(exist_ok=True)

file_path = output_folder / "air_quality.csv"

with open(file_path, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "date", "city", "pm25", "pm10", "no2", "aqi"
    ])

    for city, base_aqi in cities.items():
        for day in range(40):
            current_date = start_date + timedelta(days=day)

            aqi = max(
                0,
                min(500, base_aqi + random.randint(-35, 35))
            )

            pm25 = round(aqi * 0.35 + random.uniform(2, 12), 2)
            pm10 = round(aqi * 0.65 + random.uniform(5, 20), 2)
            no2 = round(aqi * 0.15 + random.uniform(2, 8), 2)

            writer.writerow([
                current_date.isoformat(),
                city,
                pm25,
                pm10,
                no2,
                aqi
            ])

print("Dataset created successfully!")
print("Total records: 200")
print("Saved at: data/air_quality.csv")
