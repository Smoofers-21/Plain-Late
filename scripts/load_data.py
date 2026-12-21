import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.dialects.postgresql import insert

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])

def insert_skip_duplicates(pd_table, conn, keys, data_iter):
    rows = [dict(zip(keys, row)) for row in data_iter]
    stmt = insert(pd_table.table).values(rows).on_conflict_do_nothing()
    conn.execute(stmt)



#Load the dataset
df = pd.read_csv("data/raw/flights/T_ONTIME_REPORTING.csv", dtype={"CRS_DEP_TIME": str})
#Filter flights originating from XNA
df = df[df["ORIGIN"] == "XNA"].copy()
#Standardize departure time
df["CRS_DEP_TIME"] = df["CRS_DEP_TIME"].str.zfill(4)
#Combine date and time
df["FL_DATE"] = pd.to_datetime(df["FL_DATE"],
    format="%m/%d/%Y %I:%M:%S %p")

df["FL_DATE"] = df["FL_DATE"].dt.strftime("%m/%d/%Y")
combined = df["FL_DATE"] + " " + df["CRS_DEP_TIME"]
#Convert to datetime
df["scheduled_departure"] = pd.to_datetime(
    combined,
    format="%m/%d/%Y %H%M"
)

df["scheduled_departure"] = df["scheduled_departure"].dt.tz_localize("America/Chicago")

#Nullable fields in dataset
df["DEP_DELAY"] = df["DEP_DELAY"].astype("Int64")
df["DEP_DEL15"] = df["DEP_DEL15"].astype("boolean")
df["CANCELLED"] = df["CANCELLED"].astype("boolean")

#Convert flight date back to date object
df["flight_date"] = pd.to_datetime(df["FL_DATE"],format="%m/%d/%Y").dt.date

df = df.rename(columns={"OP_UNIQUE_CARRIER": "carrier", 
    "DEST": "destination", 
    "DEP_DELAY": "dep_delay_minutes", 
    "DEP_DEL15": "late_15", 
    "CANCELLED": "cancelled", 
    "OP_CARRIER_FL_NUM": "flight_number"})

df = df.drop(columns=["DAY_OF_WEEK", 
    "ORIGIN",
    "FL_DATE",
    "CRS_DEP_TIME",
    "DEP_TIME",
    "CARRIER_DELAY",
    "WEATHER_DELAY",
    "NAS_DELAY",
    "SECURITY_DELAY",
    "LATE_AIRCRAFT_DELAY"])



#Weather dataset
weather_df = pd.read_csv("data/raw/weather/open-meteo-36.27N94.30W387m.csv", skiprows=3)

weather_df["time"] = pd.to_datetime(weather_df["time"])
weather_df["time"] = weather_df["time"].dt.tz_localize("America/Chicago")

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
    df.to_sql("flights", conn, if_exists="append", index=False,method=insert_skip_duplicates)
    weather_df.to_sql("weather", conn, if_exists="append", index=False,method=insert_skip_duplicates)

with engine.connect() as conn:
    print("Weather records:", conn.execute(text("SELECT COUNT(*) FROM weather")).scalar())
    print("Flight records:", conn.execute(text("SELECT COUNT(*) FROM flights")).scalar())
