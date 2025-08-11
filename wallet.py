import json
import os

WALLET_FILE = "sim_wallet.json"

# Ініціалізуємо гаманець, якщо його ще нема
def init_wallet():
    if not os.path.exists(WALLET_FILE):
        wallet = {
            "USDT": 1000.0,   # Стартова сума
            "TOKEN": 0.0,
            "buy_price": None
        }
        save_wallet(wallet)

def load_wallet():
    with open(WALLET_FILE, "r") as f:
        return json.load(f)

def save_wallet(wallet):
    with open(WALLET_FILE, "w") as f:
        json.dump(wallet, f, indent=4)

def simulate_buy(price, quantity):
    wallet = load_wallet()
    cost = price * quantity

    if wallet["USDT"] >= cost:
        wallet["USDT"] -= cost
        wallet["TOKEN"] += quantity
        wallet["buy_price"] = price
        save_wallet(wallet)
        print(f"[SIM BUY] Куплено {quantity} токенів по {price} USDT. Залишок USDT: {wallet['USDT']:.2f}")
    else:
        print("[SIM BUY] Недостатньо USDT!")

def simulate_sell(price):
    wallet = load_wallet()
    token_qty = wallet["TOKEN"]
    if token_qty > 0:
        revenue = token_qty * price
        wallet["USDT"] += revenue
        profit = revenue - (wallet["buy_price"] * token_qty)
        print(f"[SIM SELL] Продано {token_qty} токенів по {price} USDT. Прибуток: {profit:.2f} USD.")
        wallet["TOKEN"] = 0.0
        wallet["buy_price"] = None
        save_wallet(wallet)
    else:
        print("[SIM SELL] Немає токенів для продажу.")

def get_wallet_status():
    return load_wallet()
