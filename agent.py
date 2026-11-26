import os
import requests
from dotenv import load_dotenv

load_dotenv(".env")

API_KEY = os.getenv("CMC_API_KEY")
BASE_URL = "https://pro-api.coinmarketcap.com"
HEADERS = {"X-CMC_PRO_API_KEY": API_KEY, "Accept": "application/json"}

def get_top_gainers():
    url = f"{BASE_URL}/v1/cryptocurrency/listings/latest"
    params = {"limit": 5, "sort": "percent_change_24h", "sort_dir": "desc", "convert": "USD"}
    r = requests.get(url, headers=HEADERS, params=params)
    data = r.json()["data"]
    print("\n📈 Top 5 Gainers (24h):")
    for coin in data:
        name = coin["name"]
        symbol = coin["symbol"]
        change = coin["quote"]["USD"]["percent_change_24h"]
        price = coin["quote"]["USD"]["price"]
        print(f"  {name} ({symbol}) — ${price:,.4f} | +{change:.2f}%")

def get_market_overview():
    url = f"{BASE_URL}/v1/global-metrics/quotes/latest"
    r = requests.get(url, headers=HEADERS)
    data = r.json()["data"]
    btc_dom = data["btc_dominance"]
    total_mcap = data["quote"]["USD"]["total_market_cap"]
    print(f"\n🌍 Market Overview:")
    print(f"  Total Market Cap: ${total_mcap:,.0f}")
    print(f"  BTC Dominance: {btc_dom:.2f}%")

def get_quote(symbol):
    url = f"{BASE_URL}/v2/cryptocurrency/quotes/latest"
    params = {"symbol": symbol.upper(), "convert": "USD"}
    r = requests.get(url, headers=HEADERS, params=params)
    data = r.json()["data"][symbol.upper()][0]
    price = data["quote"]["USD"]["price"]
    change = data["quote"]["USD"]["percent_change_24h"]
    print(f"\n💰 {symbol.upper()}: ${price:,.2f} | 24h: {change:.2f}%")

print("=== Crypto Brief Agent ===")
print("Commands: gainers | market | price <symbol> | quit")

while True:
    user_input = input("\nEnter command: ").strip().lower()
    if user_input == "quit":
        break
    elif user_input == "gainers":
        get_top_gainers()
    elif user_input == "market":
        get_market_overview()
    elif user_input.startswith("price "):
        symbol = user_input.split(" ")[1]
        get_quote(symbol)
    else:
        print("Unknown command. Try: gainers | market | price BTC | quit")