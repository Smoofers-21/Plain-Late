-- Database psql schema


-- 1. FLIGHTS TABLE

CREATE TABLE flights (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    flight_date DATE NOT NULL,
    carrier TEXT NOT NULL,
    flight_number INTEGER NOT NULL,
    destination TEXT NOT NULL,
    scheduled_departure TIMESTAMPTZ NOT NULL,
    dep_delay_minutes INTEGER,
    late_15 BOOLEAN,
    cancelled BOOLEAN NOT NULL,

    CONSTRAINT unique_flight
        UNIQUE (flight_date, carrier, flight_number)
);


-- 2. WEATHER TABLE


CREATE TABLE weather (
    forecast_hour TIMESTAMPTZ PRIMARY KEY,

    -- Temperature (°F)
    temp_f_day1 REAL,
    temp_f_day2 REAL,

    -- Relative Humidity (%)
    humidity_pct_day1 REAL,
    humidity_pct_day2 REAL,

    -- Dew Point (°F)
    dew_point_f_day1 REAL,
    dew_point_f_day2 REAL,

    -- Precipitation (inches)
    precip_in_day1 REAL,
    precip_in_day2 REAL,

    -- Rain (inches)
    rain_in_day1 REAL,
    rain_in_day2 REAL,

    -- Snowfall (inches)
    snow_in_day1 REAL,
    snow_in_day2 REAL,

    -- Weather Code (WMO)
    weather_code_day1 INTEGER,
    weather_code_day2 INTEGER,

    -- Cloud Cover (%)
    cloud_cover_pct_day1 REAL,
    cloud_cover_pct_day2 REAL,

    -- Wind Speed (mph)
    wind_mph_day1 REAL,
    wind_mph_day2 REAL,

    -- Wind Direction (degrees)
    wind_dir_deg_day1 REAL,
    wind_dir_deg_day2 REAL
);

