
-- counting flights with no late_15 value
select 
    count(*) as flights_left_out
from 
    flights
where 
    late_15 is null;

--overall rate of flights with late_15 values
select 
    count(late_15) as flights_used,
    round(100.0 * count(*) 
    filter (where late_15) / count(late_15), 1)
    as late_15_rate
from 
    flights;

-- late rate by airline
select
    carrier,
    count(late_15) as flights_used,
    round(100.0 * count(*) 
    filter (where late_15) / count(late_15), 1)
    as late_15_rate
from flights 
group by carrier
order by late_15_rate desc;

-- late rate by destination
select
    destination,
    count(late_15) as flights_used,
    round(100.0 * count(*) 
    filter (where late_15) / count(late_15), 1)
    as late_15_rate
from flights 
group by destination
order by late_15_rate desc;

-- late rate by hour
select
    extract(hour from scheduled_departure 
    at time zone 'America/Chicago') as departure_hour,
    count(late_15) as flights_used,
    round(100.0 * count(*) 
    filter (where late_15) / count(late_15), 1)
    as late_15_rate
from flights 
group by departure_hour
order by departure_hour;

-- late rate by month
select 
    extract(month from flight_date) as flight_month,
    count(late_15) as flights_used,
    round(100.0 * count(*) 
    filter (where late_15) / count(late_15), 1)
    as late_15_rate
from flights 
group by flight_month
order by flight_month;

