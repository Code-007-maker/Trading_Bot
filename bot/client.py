import os
from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv
from .logging_config import logger

# Load environment variables
load_dotenv()

def get_binance_client():
    """
    Initializes the Binance Client for Futures Testnet.
    """
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.error("Error: BINANCE_API_KEY or BINANCE_API_SECRET not found in .env file.")
        raise ValueError("Missing Binance API credentials. Please check your .env file.")

    try:
        # Set testnet=True to connect to the Futures Testnet environment
        client = Client(api_key, api_secret, testnet=True)
        
        # Manual synchronization for Futures
        # Get server time and local time to calculate offset
        import time
        server_time = client.futures_time()['serverTime']
        local_time = int(time.time() * 1000)
        client.timestamp_offset = server_time - local_time
        
        # Also set the property for good measure
        client.timestamp_synchronize = True
        
        # Verify connectivity (e.g. by ping)
        client.futures_ping()
        logger.info(f"Connected to Binance Futures Testnet. Time offset: {client.timestamp_offset}ms")
        return client
    except BinanceAPIException as e:
        logger.error(f"Error connecting to Binance: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"Error during client initialization: {str(e)}")
        raise
