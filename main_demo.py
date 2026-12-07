import time, random
print("ASTRA BOT AUTO")
print("DEMO TEST")
while True:
    price = round(random.uniform(1.05, 1.15), 5)
    rsi = random.randint(10, 90)
    print("Баасы:", price, "RSI:", rsi)
    if rsi < 30:
        print("CALL")
    elif rsi > 70:
        print("PUT")
    else:
        print("WAIT")
    time.sleep(5)
