Weather api change: we switched becuase the old data didnt deliver 1-2 previous day forcast as this new data does. it allows us to not train on future data but keep the model honest with no leaks

Removed gusts and visabilty from api call due to it not being in the updated data source. but the new source has old 1-2 day previous forcast data which is what we want

If delay probablity is asked before certain forecast times, the model will only take the previous forecast that was available at the time. if not the model will be using data that would not be available in the real world. For any prediction made more than 24 hours before the flight, only the _previous_day2 columns are allowed. _previous_day1 doesn't exist yet at that point.

weather values allow nulls so a gap in the forecast data doesn't block the load; gaps get handled during cleaning.

if a row changes in a newer BTS file, the old version stays in the database

Load script skips rows that already exist (ON CONFLICT DO NOTHING) instead of clearing the tables and reloading. Tradeoff: if a row changes in a newer BTS file, the old version stays in the database.

We use central time for flights because the data adjusts for daylights saving time, and -6 for weather because the data doesnt adjust for dst. Flight times come from BTS. Weather times come from Open-Meteo, which are always UTC-6, so the script labels them with tz_localize("-06:00"). Labeling them as Central time would make the weather an hour off during daylight saving time.

