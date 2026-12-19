Issue #1 questions

flight aware
1. how many api calls can we make to verify predictions per week
a. 1,000 per month if we do single calls or about 230 a week 
2. is there a safe guard built in to not go over the limit
a. doesnt look like there is, must build it on back end. if exeded it will start to charge to card on file
3. do all the api calls cost the same
a. no some cost more than others, ranging form .005 to .05. the call we need costs .005 per call
4. does a single call give me departure time and how long after can i get it
a. yes it gives more than just that, it also provides estimated, shceduled, and actual time. you can get it aproximately 40 minutes after departure

BTS
1. how can we download the data
a. we go to this link: https://www.transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=FGJ&QO_fu146_anzr=b0-gvzr and check Time Period: FlightDate, DayOfWeek
Airline: Reporting_Airline, Flight_Number_Reporting_Airline
Origin: Origin
Destination: Dest
Departure Performance: CRSDepTime (the scheduled time), DepTime, DepDelay, DepDel15 (late by 15+ minutes: yes or no)
Cancellations and Diversions: Cancelled
Cause of Delay: all five cause columns (CARRIER_DELAY … LATE_AIRCRAFT_DELAY) not a model input: only known after the flight

2. what are the most up to date dates 
a. latest october 2026, it seems to be two months behind on data
3. what is in the data 
a. all flights that took place in october of 2026 all over the country, we need to filter to XNA departures only
4. does the data hold sheduled and departured times
a. yes

open meteo
1. what does the data show 
-Latitude: 36.28
-Longitude: -94.31
-Hourly variables:
-Temperature (2 m)
-Relative humidity (2 m) or Dewpoint (2 m)
-Precipitation
-Rain
-Snowfall
-Weather code
-Cloud cover total
-Wind speed (10 m)
-Wind direction (10 m)
-Previous days: Day 1 and Day 2
-Temperature unit: Fahrenheit
-Wind speed unit: mph
-Precipitation unit: inch
-Timezone: America/Chicago

2. what do i need to check to know i got the right data 
a. it says lat and long, has columns that are named _previous_day1 and _previous_day2
3. is the data a forecast or actual weather
a. forecast
4. when was forecast made 
a. 1-2 days in the past