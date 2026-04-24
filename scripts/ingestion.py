
from dotenv import load_dotenv
import requests as rq
import os

# load dotenv for API access
load_dotenv()
API_KEY = os.getenv("API")

# Make the function to ingest the data and convert it from JSON to Py
def ingest(ticker):
    data = rq.get(f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&outputsize=compact&symbol={ticker}&apikey={API_KEY}")
    ingested = data.json()
    return ingested


