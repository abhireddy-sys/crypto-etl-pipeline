import psycopg2
import pandas as pd
from loguru import logger
from dotenv import load_dotenv
import os

load_dotenv()

def get_connection():
    return psycopg2.connect(
        host = os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )
def create_table_if_not_exists(conn):
    """ Create the target table if it doesn't already exist."""
    create_sql = """
    CREATE TABLE IF NOT EXISTS crypto_prices (
        id              SERIAL PRIMARY KEY,
        coin_id         VARCHAR(50),
        symbol          VARCHAR(20),
        name            VARCHAR(100),
        current_price   NUMERIC(20, 8),
        market_cap      BIGINT,
        total_volume    BIGINT,
        price_change_24h_pct NUMERIC(10, 4),
        circulating_supply   NUMERIC(30, 4),
        last_updated    TIMESTAMPTZ,
        ingested_at     TIMESTAMPTZ
    );
    """

    with conn.cursor() as cur:
        cur.execute(create_sql)
    conn.commit()
    logger.info("Table ready.")

def load_to_postgres(df: pd.DataFrame):
    """Insert Transformed dataframe into Postgres"""
    logger.info("Connecting to PostgresSQL")
    conn = get_connection()
    create_table_if_not_exists(conn)

    records = df.to_dict(orient="records")
    insert_sql = """
    INSERT INTO crypto_prices (
    coin_id, symbol, name, current_price, market_cap,
    total_volume, price_change_24h_pct, circulating_supply,
    last_updated, ingested_at
    ) VALUES (
    %(coin_id)s, %(symbol)s, %(name)s, %(current_price)s, %(market_cap)s,
    %(total_volume)s, %(price_change_24h_pct)s, %(circulating_supply)s,
    %(last_updated)s, %(ingested_at)s
    );
    """

    with conn.cursor() as cur:
        cur.executemany(insert_sql,records)
    conn.commit()
    conn.close()
    logger.success(f"Loaded {len(records)} records into crypto_price sucessfully")

if __name__ == "__main__":
    from extract import extract_crypto_prices
    from transform import transform_crypto_data
    raw = extract_crypto_prices()
    df = transform_crypto_data(raw)
    load_to_postgres(df)




