BTS Data Link: https://www.transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=FGJ&QO_fu146_anzr=b0-gvzr

Open Meteo Link: https://previous-runs-api.open-meteo.com/v1/forecast?latitude=36.28&longitude=-94.31&hourly=temperature_2m_previous_day2,rain_previous_day2,snowfall_previous_day2,precipitation_previous_day2,wind_speed_10m_previous_day2,wind_direction_10m_previous_day2,cloud_cover_previous_day2,temperature_2m_previous_day1,relative_humidity_2m_previous_day1,dew_point_2m_previous_day1,relative_humidity_2m_previous_day2,dew_point_2m_previous_day2,precipitation_previous_day1,rain_previous_day1,snowfall_previous_day1,weather_code_previous_day1,weather_code_previous_day2,cloud_cover_previous_day1,wind_speed_10m_previous_day1,wind_direction_10m_previous_day1&timezone=America%2FChicago&wind_speed_unit=mph&temperature_unit=fahrenheit&precipitation_unit=inch&start_date=2026-10-01&end_date=2026-10-31

Open-Meteo start date: February 2024

A month counts as usable only if every hour is filled for both previous_day1 and previous_day2, in every column except rain. February 2024 is the first month that passes (696 of 696 hours filled). January 2024 was missing 438 of 744 hours for day1 and 462 for day2, and December 2023 had only temperature data. Our training data starts in February 2024.

Rain is empty until December 6, 2024. That's okay because precipitation already includes rain.

We checked this with a short script that requested all 20 forecast columns for December 2023, January 2024 and February 2024, then counted the empty values in each column. Any empty hour outside the rain columns ruled a month out


column mapping:
| **Old file** | **New file** | **Same values?** |
| :--- | :--- | :--- |
| `DAY_OF_WEEK` | `DayOfWeek` | Yes |
| `FL_DATE` | `FlightDate` | No: `10/5/2026 12:00:00 AM` became `2026-10-05` |
| `OP_UNIQUE_CARRIER` | `Reporting_Airline` | Yes |
| `OP_CARRIER_FL_NUM` | `Flight_Number_Reporting_Airline` | Yes |
| `ORIGIN` | `Origin` | Yes |
| `DEST` | `Dest` | Yes |
| `CRS_DEP_TIME` | `CRSDepTime` | Yes |
| `DEP_TIME` | `DepTime` | Yes |
| `DEP_DELAY` | `DepDelay` | Yes |
| `DEP_DEL15` | `DepDel15` | Yes |
| `CANCELLED` | `Cancelled` | Yes |
| `CARRIER_DELAY` | `CarrierDelay` | Yes |
| `WEATHER_DELAY` | `WeatherDelay` | Yes |
| `NAS_DELAY` | `NASDelay` | Yes |
| `SECURITY_DELAY` | `SecurityDelay` | Yes |
| `LATE_AIRCRAFT_DELAY` | `LateAircraftDelay` | Yes |


