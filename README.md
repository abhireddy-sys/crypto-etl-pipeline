# Crypto Price ETL Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline that pulls live cryptocurrency 
price data from the CoinGecko API, cleans and validates it, and loads it into a 
PostgreSQL database.

## Architecture

CoinGecko API → Extract (Python/requests) → Transform (pandas) → Load (PostgreSQL)


- **Extract**: Pulls live price data for 5 major coins (BTC, ETH, SOL, ADA, DOGE) from the CoinGecko REST API
- **Transform**: Cleans data types, renames columns, adds ingestion timestamps, and drops records with missing critical fields
- **Load**: Inserts records into a PostgreSQL table, creating the schema automatically if it doesn't exist

## Tech Stack

- **Python 3.12**
- **pandas** — data transformation
- **psycopg2** — PostgreSQL connection
- **PostgreSQL** — data warehouse
- **loguru** — structured logging
- **python-dotenv** — environment variable management

## Key Engineering Decisions

- **Separation of concerns**: extract/transform/load are isolated into separate modules, each independently testable
- **Error handling**: explicit handling for timeouts, HTTP errors, and unexpected exceptions at each pipeline stage
- **Data quality checks**: rows with missing price data are dropped and logged as warnings rather than silently inserted
- **Idempotent table creation**: uses `CREATE TABLE IF NOT EXISTS` so the pipeline can be re-run safely
- **Batch inserts**: uses `executemany` for efficient bulk loading instead of row-by-row inserts
- **Structured logging**: all pipeline runs are logged to both console and a rotating log file for observability
- **Credentials never hardcoded**: all secrets are loaded from environment variables via `.env`

## How to Run

1. Clone this repo and navigate into it
2. Create a virtual environment:
```bash
   python3 -m venv venv
   source venv/bin/activate
```
3. Install dependencies:
```bash
   pip install -r requirements.txt
```
4. Copy `.env.example` to `.env` and fill in your PostgreSQL credentials:
```bash
   cp .env.example .env
```
5. Make sure PostgreSQL is running and the database exists
6. Run the pipeline:
```bash
   python pipeline.py
```

## Sample Output

| name     | current_price | price_change_24h_pct | ingested_at                  |
|----------|---------------|----------------------|-------------------------------|
| Bitcoin  | 58543.00      | -2.90                | 2026-06-30 15:21:14           |
| Ethereum | 1574.92       | -2.87                | 2026-06-30 15:21:14           |

## Possible Future Improvements

- Schedule with Apache Airflow instead of manual runs
- Add unit tests for transform logic
- Add a dead-letter table for records that fail data quality checks
- Containerize with Docker for easier deployment