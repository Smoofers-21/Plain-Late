Columns types database

FLIGHTS:

| column | from BTS | Notes | type | nullable |
|  |  |  |  |  |
| id | none | auto nuber PK | integer generated always as identity | not null |
| flight_date | FL_DATE |  | date | not null |
| carrier | OP_UNIQUE_CARRIER |  | text | not null |
| flight_number | OP_CARRIER_FL_NUM |  | int | not null |
| destination | DEST |  | text | not null |
| scheduled_departure | FL_DATE + CRS_DEP_TIME |  | timestamptz | not null |
| dep_delay_minutes | DEP_DELAY | empty if cancelled | int |  |
| late_15 | DEP_DEL15 | what model predicts | bool |  |
| cancelled | CANCELLED |  | bool | not null |


Weather:

| column | from Open-Meteo | Notes | type | nullable |
|  |  |  |  |  |
| forecast_hour | time |  | timestamptz | not null |
| temp_f_day1 | temperature_2m_previous_day1 (°F) |  | real |  |
| temp_f_day2 | temperature_2m_previous_day2 (°F) |  | real |  |
| humidity_pct_day1 | relative_humidity_2m_previous_day1 (%) |  | real |  |
| humidity_pct_day2 | relative_humidity_2m_previous_day2 (%) |  | real |  |
| dew_point_f_day1 | dew_point_2m_previous_day1 (°F) |  | real |  |
| dew_point_f_day2 | dew_point_2m_previous_day2 (°F) |  | real |  |
| precip_in_day1 | precipitation_previous_day1 (inch) |  | real |  |
| precip_in_day2 | precipitation_previous_day2 (inch) |  | real |  |
| rain_in_day1 | rain_previous_day1 (inch) |  | real |  |
| rain_in_day2 | rain_previous_day2 (inch) |  | real |  |
| snow_in_day1 | snowfall_previous_day1 (inch) |  | real |  |
| snow_in_day2 | snowfall_previous_day2 (inch) |  | real |  |
| weather_code_day1 | weather_code_previous_day1 (wmo code) |  | int |  |
| weather_code_day2 | weather_code_previous_day2 (wmo code) |  | int |  |
| cloud_cover_pct_day1 | cloud_cover_previous_day1 (%) |  | real |  |
| cloud_cover_pct_day2 | cloud_cover_previous_day2 (%) |  | real |  |
| wind_mph_day1 | wind_speed_10m_previous_day1 (mp/h) |  | real |  |
| wind_mph_day2 | wind_speed_10m_previous_day2 (mp/h) |  | real |  |
| wind_dir_deg_day1 | wind_direction_10m_previous_day1 (°) |  | real |  |
| wind_dir_deg_day2 | wind_direction_10m_previous_day2 (°) |  | real |  |
