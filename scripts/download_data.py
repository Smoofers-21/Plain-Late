import io
import zipfile
import pandas as pd
import requests
import os

def download_flights(year, month):
    final_path = f"data/raw/flights/flights_{year}_{month:02d}.csv"

    if os.path.exists(final_path):
        print(f"file already exists: {final_path}")
        return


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

download_flights(2024, 2)
