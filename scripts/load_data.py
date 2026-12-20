import pandas as pd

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
#Timezone
df["scheduled_departure"] = df["scheduled_departure"].dt.tz_localize("America/Chicago")

#Nullable fields in dataset
df["DEP_DELAY"] = df["DEP_DELAY"].astype("Int64")
df["DEP_DEL15"] = df["DEP_DEL15"].astype("boolean")
df["CANCELLED"] = df["CANCELLED"].astype("boolean")

#Convert flight date back to date object
df["flight_date"] = pd.to_datetime(df["FL_DATE"],format="%m/%d/%Y").dt.date

#Drop & rename columns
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

#Print
print(df.head())
print("XNA flights:", len(df))
# 1449 XNA flights in the dataset

print(df[["flight_date", "scheduled_departure"]].head())
print(df.dtypes)
