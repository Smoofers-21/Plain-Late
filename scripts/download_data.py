import io
import zipfile
import pandas as pd
import requests
import os
import calendar
import time

def download_flights(year, month):
    final_path = f"data/raw/flights/flights_{year}_{month:02d}.csv"

    if os.path.exists(final_path):
        print(f"file already exists: {final_path}")
        return "skipped"


    print(f"downloading data for {year}-{month:02d}")

    response = requests.get(f"https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_{year}_{month}.zip",
        timeout=60)
    response.raise_for_status()

    with zipfile.ZipFile(io.BytesIO(response.content)) as z:
        csv_name = [n for n in z.namelist() if n.endswith(".csv")][0]
        with z.open(csv_name) as f:
            flights = pd.read_csv(f, dtype=str)

    flights = flights[flights["Origin"] == "XNA"].copy()


    draft_path = final_path + ".draft"

    flights.to_csv(draft_path, index=False)
    os.replace(draft_path, final_path)

    print(f"downloaded {len(flights)} rows for {year}-{month:02d}")
    return "saved"


def download_weather(year, month):
    final_path = f"data/raw/weather/weather_{year}_{month:02d}.csv"

    if os.path.exists(final_path):
        print(f"file already exists: {final_path}")
        return "skipped"

    print(f"downloading weather data for {year}-{month:02d}")

    url = "https://previous-runs-api.open-meteo.com/v1/forecast"

    last_day = calendar.monthrange(year, month)[1]
    start_date = f"{year}-{month:02d}-01"
    end_date = f"{year}-{month:02d}-{last_day:02d}"

    params = {
        "latitude": 36.28,
        "longitude": -94.31,
        "hourly": "temperature_2m_previous_day2,"
        "rain_previous_day2,"
        "snowfall_previous_day2,"
        "precipitation_previous_day2,"
        "wind_speed_10m_previous_day2,"
        "wind_direction_10m_previous_day2,"
        "cloud_cover_previous_day2,"
        "temperature_2m_previous_day1,"
        "relative_humidity_2m_previous_day1,"
        "dew_point_2m_previous_day1,"
        "relative_humidity_2m_previous_day2,"
        "dew_point_2m_previous_day2,"
        "precipitation_previous_day1,"
        "rain_previous_day1,"
        "snowfall_previous_day1,"
        "weather_code_previous_day1,"
        "weather_code_previous_day2,"
        "cloud_cover_previous_day1,"
        "wind_speed_10m_previous_day1,"
        "wind_direction_10m_previous_day1",
        "timezone": "America/Chicago",
        "wind_speed_unit": "mph",
        "temperature_unit": "fahrenheit",
        "precipitation_unit": "inch",
        "start_date": start_date,
        "end_date": end_date,
        "format": "csv"
    }

    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()

    draft_path = final_path + ".draft"

    with open(draft_path, "wb") as f:
        f.write(response.content)

    os.replace(draft_path, final_path)

    print(f"saved weather for {year}-{month:02d}")
    return "saved"


months = []

for year in range(2023, 2027):
    for month in range(1, 13):
        if (year, month) >= (2024, 2) and (year, month) <= (2026, 10):
            months.append((year, month))

print(len(months), months[0], months[-1])
os.makedirs("data/raw/flights", exist_ok=True)
os.makedirs("data/raw/weather", exist_ok=True)

counts = {"saved": 0, "skipped": 0}
failed = []

for year, month in months:
    for download in (download_flights, download_weather):
        try:
            result = download(year,month)
            counts[result] += 1
        except Exception as error:
            result = "failed"
            failed.append((year, month, download.__name__))
            print(f"failed to download {download.__name__} for {year}-{month:02d}: {error}")

        if result != "skipped":
            time.sleep(1)

print(counts)
print("failed downloads:", failed)
