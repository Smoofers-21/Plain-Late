# Plain-Late

## Setup
You need Python 3.14. Run these from the repo root.

Create a virtual environment, which keeps this project's packages separate from the rest of your computer (first time only):

```
python3 -m venv .venv
```

Activate it (every time you open a new terminal):

```
source .venv/bin/activate
```

Install the packages (first time only):

```
pip install -r requirements.txt
```

## Download the data
From the repo root, with the virtual environment active:

```
python scripts/download_data.py
```

This saves monthly XNA flights and weather forecasts to `data/raw/`. Running it again skips months you already have.

## Load the data into Postgres
You need a running Postgres server. On a Mac, open [Postgres.app](https://postgresapp.com) and click Start.

**First time only:** create the database and its tables.

```
createdb plain_late
psql plain_late -f sql/schema.sql
```

Then create a file named `.env` in the repo root with your connection string. This file is never committed. If your Postgres needs a login, use `postgresql+psycopg://USER:PASSWORD@localhost:5432/plain_late`.

```
DATABASE_URL=postgresql+psycopg://localhost:5432/plain_late
```

**Load the files**, from the repo root with the virtual environment active:

```
python scripts/load_data.py
```

With all months from February 2024 through October 2026, it should end with:

```
Weather records: 24096
Flight records: 38341
```

Running it again skips rows that are already loaded, so the counts stay the same.

