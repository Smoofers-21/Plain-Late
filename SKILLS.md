# Plain Late: my skill levels

**Levels:** 1 = Show me, 2 = Guide me, 3 = Nudge me, 4 = On my own

Starting levels are guesses, so change any that feel wrong. To move up a level, do the skill
twice without much help, then explain it in your own words.

## Technical

| Skill | Level | Proof (pull request or note) |
|---|---|---|
| Python basics (functions, files, loops) | 2 | |
| Virtual environments and packages | 1 | |
| Calling APIs from Python | 1 | |
| Handling errors and retries | 1 | |
| SQL queries | 2 | |
| Database design | 2 | |
| Cleaning data with pandas | 1 | |
| Charts and data exploration | 1 | |
| Training and testing a model | 1 | |
| Building an API with FastAPI | 1 | |
| Automated tests (pytest) | 1 | |
| Scheduled jobs | 1 | |
| Docker | 1 | |
| Deploying to Azure | 2 | |
| Git branches and pull requests | 2 | |
| Keeping keys and costs safe | 1 | |

## On the job

| Skill | Level | Proof |
|---|---|---|
| Breaking work into tickets | 1 | |
| Estimating time | 1 | |
| Reading errors and debugging | 2 | |
| Reading documentation | 2 | |
| Reviewing code | 1 | |
| Checking AI output before using it | 2 | |
| Writing technical docs | 2 | |
| Explaining tradeoffs and decisions | 2 | |
| Updates for non-technical people | 3 | |
| Demoing my work | 3 | |

## Log

**Note for Claude:** at the end of every session, add or update the log row for the ticket (date,
ticket, estimate). Leave "Actual" and "What I learned" as TODO and ask me for them. Don't change
my skill levels; I do that myself.

| Date | Ticket | Estimate | Actual | What I learned |
|---|---|---|---|---|
| 2026-12-17 | #1 Check data sources | 2 hrs | 2 hrs 15 min | I learned that finding the right data is hard and then putting it into tickets has to be really detailed and thourough |
| 2026-12-19 | #3 load flights and weather into postgres | 1 hr | 1 hr 15 min | i revised my sql schema making as well as learned how to use psql directly on my computer to run and make databases. i also practiced making a database and designing tables and column types |
| 2026-12-20 | #3 load script (scripts/load_data.py) | 1.5 hrs | 2hrs | i learned some of the comands used in pd that help us move the data into psql and how to debug errors. i also reviwed some of the core concepts such as rename and drop. |
| 2026-12-23 | #5 download script (scripts/download_data.py) | 4 hrs | 5hrs 30 min | i learned how the loops can be used to make sure a script runs the amount of times needed and doesnt stop when a pull fails, also i learned how to work with two types of apis, one that brings a zip and one that has specific fields to call on. |
| 2026-12-25 | #7 load all months (scripts/load_data.py) | 2 hrs 35 min | 3hrs 15 min | I learened about scripting a loop for multiple months as well as making a uniform time by changing the time to all match. |
