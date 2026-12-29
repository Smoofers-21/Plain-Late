Weather api change: we switched becuase the old data didnt deliver 1-2 previous day forcast as this new data does. it allows us to not train on future data but keep the model honest with no leaks

Removed gusts and visabilty from api call due to it not being in the updated data source. but the new source has old 1-2 day previous forcast data which is what we want

If delay probablity is asked before certain forecast times, the model will only take the previous forecast that was available at the time. if not the model will be using data that would not be available in the real world. For any prediction made more than 24 hours before the flight, only the _previous_day2 columns are allowed. _previous_day1 doesn't exist yet at that point.

weather values allow nulls so a gap in the forecast data doesn't block the load; gaps get handled during cleaning.

if a row changes in a newer BTS file, the old version stays in the database

Load script skips rows that already exist (ON CONFLICT DO NOTHING) instead of clearing the tables and reloading. Tradeoff: if a row changes in a newer BTS file, the old version stays in the database.

We use central time for flights because the data adjusts for daylights saving time, and -6 for weather because the data doesnt adjust for dst. Flight times come from BTS. Weather times come from Open-Meteo, which are always UTC-6, so the script labels them with tz_localize("-06:00"). Labeling them as Central time would make the weather an hour off during daylight saving time.


We plan to use FlightAware for both upcoming flights and the results we score against. BTS can't give us upcoming flights because it runs about 2 months behind. FlightAware's `scheduled_departures` lookup reaches 2 days ahead, which matches version 1.

We look up the whole airport instead of one flight at a time. FlightAware charges $0.005 per page of up to 15 flights, and XNA averages about 38 flights a day. One lookup per flight would cost about $5.75 a month, over the $5 free credit. Whole-airport lookups once a day cost about $1.35 a month: $0.45 for results and $0.90 for the next 2 days of flights. Tradeoff: both jobs share the same $5, so checking more often uses it up faster, and the code needs a hard cap.

Other options we looked at: Aviationstack (future flights need a paid plan, about $50 a month), AeroDataBox (free limit is unclear), and guessing from past BTS schedules (free, but misses schedule changes and new flights).

Still to check: that the Personal plan allows `scheduled_departures`. One test call will tell us.
