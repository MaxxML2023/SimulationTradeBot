import requests
import json
import os
from datetime import datetime
from time import sleep


FILE = 'sim_trades.json'


def format_price(p):
    return f"{p:,.8f}" if p < 1 else f"{p:,.2f}"


def load_trades():
    if os.path.exists(FILE):
        with open(FILE, 'r') as f:
            return json.load(f)
    return []


def save_trades(trades):
    with open(FILE, 'w') as f:
        json.dump(trades, f, indent=2)


def buy():
    symbol = input("Введи пару (наприклад BTCUSDT): ").upper()
    quantity = float(input("Введи кількість: "))

    try:
        url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
        response = requests.get(url)
        data = response.json()

        price = float(data['price'])
        trade = {
            "symbol": symbol,
            "quantity": quantity,
            "buy_price": price,
            "time": datetime.now().isoformat()
        }

        trades = load_trades()
        trades.append(trade)
        save_trades(trades)

        print(f"\n[✔] Куплено {quantity} {symbol} по ціні {format_price(price)} USDT\n")
    except Exception as e:
        print(f"[!] Помилка: {e}")


def check_profits():
    trades = load_trades()
    if not trades:
        print("[!] Угоди відсутні.")
        return

    total_profit = 0
    total_value = 0
    total_buy = 0

    print("\n📊 Статистика угод:\n")

    for i, trade in enumerate(trades, 1):
        symbol = trade['symbol']
        quantity = trade['quantity']
        buy_price = trade['buy_price']
        buy_value = buy_price * quantity

        try:
            url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
            response = requests.get(url)
            data = response.json()
            current_price = float(data['price'])
        except:
            print(f"[!] Не вдалося отримати ціну для {symbol}")
            continue

        current_value = current_price * quantity
        profit = current_value - buy_value
        profit_percent = (profit / buy_value) * 100

        total_profit += profit
        total_value += current_value
        total_buy += buy_value

        print(f"#{i}. {symbol}")
        print(f"  ▸ Кількість: {quantity}")
        print(f"  ▸ Куплено по: {format_price(buy_price)} USDT")
        print(f"  ▸ Поточна ціна: {format_price(current_price)} USDT")
        print(f"  ▸ Сума покупки: {buy_value:,.2f} USDT")
        print(f"  ▸ Поточна вартість: {current_value:,.2f} USDT")

        if profit >= 0:
            print(f"  ✅ Прибуток: +{profit:,.2f} USDT (+{profit_percent:.2f}%)\n")
        else:
            print(f"  ❌ Збиток: {profit:,.2f} USDT ({profit_percent:.2f}%)\n")

        sleep(0.3)  # щоб не заспамити API

    print("📈 Загальний результат:")
    print(f"  ▸ Вкладено: {total_buy:,.2f} USDT")
    print(f"  ▸ Поточна вартість: {total_value:,.2f} USDT")
    if total_profit >= 0:
        print(f"  ✅ Загальний прибуток: +{total_profit:,.2f} USDT")
    else:
        print(f"  ❌ Загальний збиток: {total_profit:,.2f} USDT")


def clear_trades():
    confirm = input("❗ Точно очистити всі угоди? (y/n): ")
    if confirm.lower() == 'y':
        if os.path.exists(FILE):
            os.remove(FILE)
        print("[✔] Угоди очищено.")
    else:
        print("[i] Скасовано.")


def menu():
    while True:
        print("\n====== SIMULATOR TRADER ======")
        print("1 - Купити зараз")
        print("2 - Перевірити прибуток")
        print("3 - Очистити всі угоди")
        print("0 - Вийти")
        choice = input(">> ")

        if choice == '1':
            buy()
        elif choice == '2':
            check_profits()
        elif choice == '3':
            clear_trades()
        elif choice == '0':
            print("До зустрічі!")
            break
        else:
            print("Невірний вибір!")


if __name__ == "__main__":
    menu()
