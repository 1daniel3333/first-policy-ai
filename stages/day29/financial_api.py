# financial_api.py
import urllib.request
import json
import re

MOCK_DATA = {
    "VT": 125.40,
    "VOO": 510.25,
    "0050": 185.30,
    "USDTWD": 32.50
}

def fetch_live_price(symbol):
    """
    Fetch live price from Yahoo Finance Chart API.
    Falls back to MOCK_DATA on failure.
    """
    yahoo_symbol = symbol
    if symbol == "0050":
        yahoo_symbol = "0050.TW"
    elif symbol == "USDTWD":
        yahoo_symbol = "TWD=X"
        
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{yahoo_symbol}"
    
    try:
        req = urllib.request.Request(
            url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        )
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode())
            meta = data["chart"]["result"][0]["meta"]
            price = meta["regularMarketPrice"]
            return round(price, 2)
    except Exception as e:
        # Fallback to Mock
        return MOCK_DATA.get(symbol, 100.0)

def get_financial_dashboard():
    vt_price = fetch_live_price("VT")
    voo_price = fetch_live_price("VOO")
    tw_price = fetch_live_price("0050")
    usdtwd = fetch_live_price("USDTWD")
    
    return {
        "VT_usd": vt_price,
        "VOO_usd": voo_price,
        "0050_twd": tw_price,
        "USDTWD_rate": usdtwd,
        "VT_twd_equivalent": round(vt_price * usdtwd, 1),
        "VOO_twd_equivalent": round(voo_price * usdtwd, 1)
    }

if __name__ == "__main__":
    print("Fetching Financial Dashboard:")
    data = get_financial_dashboard()
    print(json.dumps(data, indent=2, ensure_ascii=False))
