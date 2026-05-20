import os
import time
import hmac
import hashlib
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

BASE_URL = "https://testnet.binancefuture.com"


def send_signed_request(http_method, url_path, payload):

    query_string = "&".join(
        [f"{key}={value}" for key, value in payload.items()]
    )

    signature = hmac.new(
        API_SECRET.encode("utf-8"),
        query_string.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()

    url = f"{BASE_URL}{url_path}?{query_string}&signature={signature}"

    headers = {
        "X-MBX-APIKEY": API_KEY
    }

    response = requests.request(
        http_method,
        url,
        headers=headers
    )

    return response.json()