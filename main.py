import requests
from datetime import date, timedelta

end = date.today()
start = end - timedelta(days=45)
url = f"https://api.frankfurter.app/{start}..{end}?from=EUR&to=USD"
print("=== ASTRA BOT ===")
try:
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    rates = response.json()["rates"]
    prices = [rates[k]["USD"] for k in sorted(rates)]
    changes = [prices[i] - prices[i-1] for i in range(1, len(prices))][-14:]
    if len(changes) < 14:
        raise ValueError("Маалымат жетишсиз")
    gains = sum(x for x in changes if x > 0) / 14
    losses = sum(-x for x in changes if x < 0) / 14
    rsi = 100 if losses == 0 else 100 - 100 / (1 + gains / losses)
    signal = "CALL" if rsi < 30 else "PUT" if rsi > 70 else "WAIT"
    print("EUR/USD:", prices[-1])
    print("RSI:", round(rsi, 2))
    print("SIGNAL:", signal)
except Exception as e:
    print("ERROR:", e)
