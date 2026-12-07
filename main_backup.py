import requests
import time

print("ASTRA BOT RSI")

while True:
    try:
        url = "https://api.frankfurter.app/2026-11-01..2026-12-07?from=EUR&to=USD"
        data = requests.get(url, timeout=20).json()["rates"]

        prices = [data[k]["USD"] for k in sorted(data)]
        changes = [prices[i] - prices[i-1] for i in range(1, len(prices))][-14:]

        gains = sum(x for x in changes if x > 0) / 14
        losses = sum(-x for x in changes if x < 0) / 14

        rsi = 100 if losses == 0 else 100 - 100 / (1 + gains / losses)

        signal = "CALL" if rsi < 30 else "PUT" if rsi > 70 else "WAIT"

        print("EUR/USD:", prices[-1])
        print("RSI:", round(rsi, 2))
        print("SIGNAL:", signal)
        print("----------------")

    except Exception as e:
        print("ERROR:", e)

    time.sleep(60)
