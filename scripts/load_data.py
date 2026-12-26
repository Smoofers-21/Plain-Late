import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.dialects.postgresql import insert
import glob


load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])

def insert_skip_duplicates(pd_table, conn, keys, data_iter):
    rows = [dict(zip(keys, row)) for row in data_iter]
    stmt = insert(pd_table.table).values(rows).on_conflict_do_nothing()
    conn.execute(stmt)



flight_columns = [
    "FlightDate",
    "Reporting_Airline",
    "Flight_Number_Reporting_Airline",
    "Dest",
    "CRSDepTime",
    "DepDelay",
    "DepDel15",
    "Cancelled",
]
flight_tables = []
for path in sorted(glob.glob("data/raw/flights/flights_*.csv")):
    flight_tables.append(pd.read_csv(path, usecols=flight_columns, dtype={"CRSDepTime": str}))
df = pd.concat(flight_tables, ignore_index=True)


weather_tables = []
for path in sorted(glob.glob("data/raw/weather/weather_*.csv")):
    weather_tables.append(pd.read_csv(path, skiprows=3))
weather_df = pd.concat(weather_tables, ignore_index=True)

print("Flight rows read:", len(df))
print("Weather rows read:", len(weather_df))

df["CRSDepTime"] = df["CRSDepTime"].str.zfill(4)
combined = df["FlightDate"] + " " + df["CRSDepTime"]
df["scheduled_departure"] = pd.to_datetime(combined, 
    format="%Y-%m-%d %H%M")
df["scheduled_departure"] = df["scheduled_departure"].dt.tz_localize("America/Chicago")

#nullable fields
df["DepDelay"] = df["DepDelay"].astype("Int64")
df["DepDel15"] = df["DepDel15"].astype("boolean")
df["Cancelled"] = df["Cancelled"].astype("boolean")

df["flight_date"] = pd.to_datetime(df["FlightDate"], format="%Y-%m-%d").dt.date

df = df.rename(columns={
    "Reporting_Airline": "carrier",
    "Flight_Number_Reporting_Airline": "flight_number",
    "Dest": "destination",
    "DepDelay": "dep_delay_minutes",
    "DepDel15": "late_15",
    "Cancelled": "cancelled",
})
df = df.drop(columns=["FlightDate", "CRSDepTime"])


#Open-Meteo times are always UTC-6, even during daylight saving time
weather_df["time"] = pd.to_datetime(weather_df["time"])
weather_df["time"] = weather_df["time"].dt.tz_localize("-06:00")

weather_df = weather_df.rename(columns={"time": "forecast_hour",
    "temperature_2m_previous_day1 (°F)": "temp_f_day1",
    "temperature_2m_previous_day2 (°F)": "temp_f_day2",
    "relative_humidity_2m_previous_day1 (%)": "humidity_pct_day1",
    "relative_humidity_2m_previous_day2 (%)": "humidity_pct_day2",
    "dew_point_2m_previous_day1 (°F)": "dew_point_f_day1",
    "dew_point_2m_previous_day2 (°F)": "dew_point_f_day2",
    "precipitation_previous_day1 (inch)": "precip_in_day1",
    "precipitation_previous_day2 (inch)": "precip_in_day2",
    "rain_previous_day1 (inch)": "rain_in_day1",
    "rain_previous_day2 (inch)": "rain_in_day2",
    "snowfall_previous_day1 (inch)": "snow_in_day1",
    "snowfall_previous_day2 (inch)": "snow_in_day2",
    "weather_code_previous_day1 (wmo code)": "weather_code_day1",
    "weather_code_previous_day2 (wmo code)": "weather_code_day2",
    "cloud_cover_previous_day1 (%)": "cloud_cover_pct_day1",
    "cloud_cover_previous_day2 (%)": "cloud_cover_pct_day2",
    "wind_speed_10m_previous_day1 (mp/h)": "wind_mph_day1",
    "wind_speed_10m_previous_day2 (mp/h)": "wind_mph_day2",
    "wind_direction_10m_previous_day1 (°)": "wind_dir_deg_day1",
    "wind_direction_10m_previous_day2 (°)": "wind_dir_deg_day2"})


with engine.begin() as conn:
    df.to_sql("flights", conn, if_exists="append", index=False, method=insert_skip_duplicates, chunksize=1000)
    weather_df.to_sql("weather", conn, if_exists="append", index=False, method=insert_skip_duplicates, chunksize=1000)

with engine.connect() as conn:
    print("Weather records:", conn.execute(text("SELECT COUNT(*) FROM weather")).scalar())
    print("Flight records:", conn.execute(text("SELECT COUNT(*) FROM flights")).scalar())
