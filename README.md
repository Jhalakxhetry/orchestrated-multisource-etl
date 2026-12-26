# Orchestrated Multisource ETL
Watch me build it live: [YouTube Video] (https://www.youtube.com/playlist?list=PLYC5RsEnBn9c)

Loads a CSV, an API and a JSON file into PostgreSQL, builds a sales table and runs it all with Prefect.

## Tools

Docker, PostgreSQL, Python, SQL, Prefect

## Run it

1. Copy `.env.example` to `.env` and set a password
2. `docker compose up -d postgres`
3. `pip install -r requirements.txt`
4. `Get-Content sql/create_tables.sql | docker compose exec -T postgres psql -U etl_user -d etl_db`
5. `python scripts/pipeline.py` (enter the same password)