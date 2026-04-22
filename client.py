from dotenv import load_dotenv
from binance.client import Client
import os

load_dotenv()

def get_client():
    return Client(
        api_key=os.getenv("API_KEY"),
        api_secret=os.getenv("API_SECRET"),
        testnet=True
    )
print("KEY:", os.getenv("API_KEY"))
print("SECRET:", os.getenv("API_SECRET"))