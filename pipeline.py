from loguru import logger
from extract import extract_crypto_prices
from transform import transform_crypto_data
from load import load_to_postgres
import sys

logger.add("pipeline.log", rotation = "1 MB", retention = "7 days", level = "INFO")

def run_pipeline():
    logger.info("="*40)
    logger.info("ETL Pipeline started")
    try:
        raw_data = extract_crypto_prices()
        df = transform_crypto_data(raw_data)
        load_to_postgres (df)
        logger.success("Pipeline Completed sucessfully")
    except Exception as e:
        logger.error(f"pipeline failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    run_pipeline()
