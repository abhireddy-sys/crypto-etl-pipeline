import requests
from loguru import logger

COINS = [ "bitcoin" , "ethereum" , "solana" , "cardano" , "dogecoin"]


def extract_crypto_prices():
    """
    Fetch current price data for top coins from CoinGecko API.
    Returns raw JSON data.
    """
    logger.info("starting Extraction from CoinGecko API...")

    url = "https://api.coingecko.com/api/v3/coins/markets"

    params = {

        "vs_currency" :"usd",
        "ids" : ",".join(COINS),
        "order" : "market_cap_desc",
        "per_page" : 10,
        "page" : 1,
        "sparkline" : False,
        "price_change_percentage" : "24h"
        
    }

    try:
        response = requests.get(url, params=params, timeout = 10)
        response.raise_for_status()
        data = response.json()
        logger.success(f"Extracted {len(data)} coins sucessfully")
        return data
    except requests.exceptions.Timeout:
        logger.error("Request Timedout")
        raise
    except requests.exceptions.HTTPError as e:
        logger.error(f"HTTP error: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error during extraction: {e}")
        raise


if __name__ == "__main__":
    data = extract_crypto_prices()
    print(data[0])