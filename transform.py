import pandas as pd  
from loguru import logger
from datetime import datetime, timezone

def transform_crypto_data(raw_data:list) -> pd.DataFrame:
    """
    Clean and transform raw API response into a structured DataFrame.

    """
    logger.info("Starting Transformation")

    df = pd.DataFrame(raw_data)
    columns = [
        "id", "symbol", "name",
        "current_price", "market_cap",
        "total_volume", "price_change_percentage_24h",
        "circulating_supply", "last_updated"
    ]

    df = df[columns]

    df = df.rename(columns={
        "id": "coin_id",
        "price_change_percentage_24h": "price_change_24h_pct"
    })

    df["current_price"] = pd.to_numeric(df["current_price"], errors = "coerce")
    df["market_cap"] = pd.to_numeric(df["market_cap"], errors="coerce")
    df["total_volume"] = pd.to_numeric(df["total_volume"], errors="coerce")
    df["price_change_24h_pct"] = pd.to_numeric(df["price_change_24h_pct"], errors="coerce")
    df["last_updated"] = pd.to_datetime(df["last_updated"], errors= "coerce")

    df["ingested_at"] = datetime.now(timezone.utc)

    before = len(df)
    df = df.dropna(subset = ["current_price"])
    after = len(df)

    if before != after:
        logger.warning(f"Dropped {before - after} rows with missing price data")

    logger.success(f"Transformation complete. {len(df)} records ready to load")
    return df

if __name__ == "__main__":
    from extract import extract_crypto_prices
    raw = extract_crypto_prices()
    df = transform_crypto_data(raw)
    print(df.head())
    print(df.dtypes)
    



