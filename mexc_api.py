import time
import hmac
import hashlib
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("MEXC_API_KEY")
API_SECRET = os.getenv("MEXC_API_SECRET")
BASE_URL = "https://api.mexc.com"
SIMULATION_MODE = os.getenv("SIMULATION_MODE", "True").lower() == "true"

def sign_request(params):
    query_string = '&'.join([f"{key}={params[key]}" for key in sorted(params)])
    signature = hmac.new(API_SECRET.encode(), query_string.encode(), hashlib.sha256).hexdigest()
    return signature

def get_klines(symbol='BNBUSDT', interval='1h', limit=100):
    url = f"{BASE_URL}/api/v3/klines"
    params = {
        'symbol': symbol,
        'interval': interval,
        'limit': limit
    }
    response = requests.get(url, params=params)
    return response.json()

def test_order(symbol, quantity):
    url = f"{BASE_URL}/api/v3/order/test"
    timestamp = int(time.time() * 1000)
    params = {
        'symbol': symbol,
        'side': 'BUY',
        'type': 'MARKET',
        'quantity': quantity,
        'timestamp': timestamp
    }
    params['signature'] = sign_request(params)
    headers = {'X-MEXC-APIKEY': API_KEY}
    response = requests.post(url, headers=headers, params=params)
    return response.status_code == 200

def place_order(symbol, quantity):
    if SIMULATION_MODE:
        print(f"[SIMULATION] Купівля {quantity} {symbol}")
        return

    url = f"{BASE_URL}/api/v3/order"
    timestamp = int(time.time() * 1000)
    params = {
        'symbol': symbol,
        'side': 'BUY',
        'type': 'MARKET',
        'quantity': quantity,
        'timestamp': timestamp
    }
    params['signature'] = sign_request(params)
    headers = {'X-MEXC-APIKEY': API_KEY}
    response = requests.post(url, headers=headers, params=params)
    print("[ORDER RESPONSE]", response.json())
