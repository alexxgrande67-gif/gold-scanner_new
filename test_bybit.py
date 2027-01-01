
import json
import time
import urllib.request
import urllib.error

BASE = "https://api.bytick.com"

def request(path):
    url = BASE + path
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "GOLD-SCANNER-Bybit-Test"}
    )

    try:
        with urllib.request.urlopen(req, timeout=20) as response:
            data = json.loads(response.read().decode())
            print(f"\nHTTP: {response.status}")
            print(f"Bybit retCode: {data.get('retCode')}")
            print(f"Bybit retMsg: {data.get('retMsg')}")
            return data
    except Exception as e:
        print(f"\nREQUEST ERROR: {type(e).__name__}: {e}")
        return None

print("===== BYBIT CONNECTION TEST =====")

print("\n1. Testing BTCUSDT 1-minute candles")

candles = request(
    "/v5/market/kline?category=linear&symbol=BTCUSDT&interval=1&limit=5"
)

if candles and candles.get("retCode") == 0:
    rows = candles["result"]["list"]
    print("Candles received:", len(rows))
    for candle in rows:
        print(candle)

print("\n2. Testing USDT perpetual contracts")

instruments = request(
    "/v5/market/instruments-info?category=linear&limit=1000"
)

if instruments and instruments.get("retCode") == 0:
    result = instruments["result"]
    items = result.get("list", [])

    print("Contracts received:", len(items))
    print("Has next page:", bool(result.get("nextPageCursor")))

    usdt = [
        x for x in items
        if x.get("quoteCoin") == "USDT"
        and x.get("status") == "Trading"
    ]

    print("Active USDT contracts:", len(usdt))
    print("Examples:", [x["symbol"] for x in usdt[:15]])

print("\n===== TEST FINISHED =====")
