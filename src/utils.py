from binance.client import Client
from config import API_KEY, API_SECRET

def get_client():
    """
    Returns a Binance Futures Client instance.
    Testnet is enabled for safe testing.
    """
    client = Client(API_KEY, API_SECRET, testnet=True)
    return client
