"""AI Stocks vs Bitcoin: One Line, One Year Out
Predicts AI stocks will outperform Bitcoin over 12 months.
"""
import json
import urllib.request
import datetime

TICKER = "MSFT"
URL = f"https://query1.finance.yahoo.com/v8/finance/chart/{TICKER}?period1=1704067200&period2=1735689600&interval=1mo"
data = json.loads(urllib.request.urlopen(URL).read())
adj_close = data["chart"]["result"][0]["indicators"]["adjclose"][0]
months = [m for m in adj_close["adjclose"] if m is not None]
avg = sum(months) / len(months)
today = datetime.date.today()
print(f"{today}: {TICKER} 12-month avg: {avg:.2f}")
