# Travel Planner

Travel Planner is a student-focused web application for exploring sample travel
destinations and planning trips around a budget. It was created for INFO8021
DevOps Strategy and Automation.

## Features

The initial website includes Home and About Us pages. Four features were added:

1. **View Destinations** lists destinations stored in PostgreSQL.
2. **Search by Budget** filters destinations by their estimated cost.
3. **Save Trip Preferences** validates a budget and travel dates and saves them
   for the demo user.
4. **Recommendations** uses the demo user's latest saved budget to suggest
   destinations, ordered from cheapest to most expensive.

Destination costs are fictional and are used for testing.

## Technologies

- Python 3.12, Flask, Flask-WTF, HTML, and CSS
- PostgreSQL and Psycopg
- Git and GitHub
- pytest and GitHub Actions
- Docker Compose and Gunicorn

## Run with Docker

Start Docker Desktop and open a terminal in the project folder. On macOS with
zsh, enter the database password when prompted:

```zsh
read -rs 'DB_PASSWORD?Docker database password: '
```

Then export the password and start the services:

```bash
export DB_PASSWORD
docker compose up --build -d
docker compose ps
```

For a fresh Docker database, run the setup scripts once. Run the second command
after the first reports that the tables were created successfully:

```bash
docker compose exec web python initialise_db.py
docker compose exec web python populate_db.py
```

Open [Travel Planner](http://127.0.0.1:5001). To verify the database connection,
open [Destinations](http://127.0.0.1:5001/destinations) and check that the sample
destinations are listed.

To stop the containers while keeping the database data, run `docker compose down`.

## Run locally

Start PostgreSQL locally. The app defaults to `localhost:5432` and connects to
`travel_planner` as `postgres`. Set and export `DB_PASSWORD` in the same terminal,
using the password for your local PostgreSQL user.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

For a fresh local database, run `python initialise_db.py` followed by
`python populate_db.py`. Then start Flask:

```bash
python -m flask --app travelplanner run
```

Open the address shown in the terminal.

## Database

- `schema.sql` defines the tables and their relationships.
- `initialise_db.py` creates the database if needed and applies the schema.
- `populate_db.py` adds sample destinations, interests, and demo trip data.

The schema contains six tables covering users, destinations, interests, trip
preferences, preference interests, and recommendations.

## Automated testing

With the dependencies installed, run:

```bash
python -m pytest -q
```

The suite contains eight route tests. Database-backed tests use mock connections
so they can run without a PostgreSQL server. The GitHub Actions workflow in
`.github/workflows/ci.yml` runs the suite on pushes to `main` and on pull requests
targeting `main`.# Travel Planner

Travel Planner is a student-focused web application for exploring sample travel
destinations and planning trips around a budget. It was created for INFO8021
DevOps Strategy and Automation.

## Features

The initial website includes Home and About Us pages. Four features were added:

1. **View Destinations** lists destinations stored in PostgreSQL.
2. **Search by Budget** filters destinations by their estimated cost.
3. **Save Trip Preferences** validates a budget and travel dates and saves them
   for the demo user.
4. **Recommendations** uses the demo user's latest saved budget to suggest
   destinations, ordered from cheapest to most expensive.

Destination costs are fictional and are used for testing.

## Technologies

- Python 3.12, Flask, Flask-WTF, HTML, and CSS
- PostgreSQL and Psycopg
- Git and GitHub
- pytest and GitHub Actions
- Docker Compose and Gunicorn

## Run with Docker

Start Docker Desktop and open a terminal in the project folder. On macOS with
zsh, enter the database password when prompted:

```zsh
read -rs 'DB_PASSWORD?Docker database password: '
```

Then export the password and start the services:

```bash
export DB_PASSWORD
docker compose up --build -d
docker compose ps
```

For a fresh Docker database, run the setup scripts once. Run the second command
after the first reports that the tables were created successfully:

```bash
docker compose exec web python initialise_db.py
docker compose exec web python populate_db.py
```

Open [Travel Planner](http://127.0.0.1:5001). To verify the database connection,
open [Destinations](http://127.0.0.1:5001/destinations) and check that the sample
destinations are listed.

To stop the containers while keeping the database data, run `docker compose down`.

## Run locally

Start PostgreSQL locally. The app defaults to `localhost:5432` and connects to
`travel_planner` as `postgres`. Set and export `DB_PASSWORD` in the same terminal,
using the password for your local PostgreSQL user.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

For a fresh local database, run `python initialise_db.py` followed by
`python populate_db.py`. Then start Flask:

```bash
python -m flask --app travelplanner run
```

Open the address shown in the terminal.

## Database

- `schema.sql` defines the tables and their relationships.
- `initialise_db.py` creates the database if needed and applies the schema.
- `populate_db.py` adds sample destinations, interests, and demo trip data.

The schema contains six tables covering users, destinations, interests, trip
preferences, preference interests, and recommendations.

## Automated testing

With the dependencies installed, run:

```bash
python -m pytest -q
```

The suite contains eight route tests. Database-backed tests use mock connections
so they can run without a PostgreSQL server. The GitHub Actions workflow in
`.github/workflows/ci.yml` runs the suite on pushes to `main` and on pull requests
targeting `main`.