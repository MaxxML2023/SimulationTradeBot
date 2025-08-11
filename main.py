from mexc_api import get_klines
from signals import simple_growth_signal
from wallet import init_wallet, simulate_buy, simulate_sell, get_wallet_status
import os
from dotenv import load_dotenv
import time

load_dotenv()
SYMBOL = os.getenv("DEFAULT_SYMBOL", "BNBUSDT")
QUANTITY = float(os.getenv("TRADE_QUANTITY", "0.1"))
SIMULATION_MODE = os.getenv("SIMULATION_MODE", "True").lower() == "true"

def run_bot():
    print("[INFO] Отримую історичні дані...")
    data = get_klines(symbol=SYMBOL, interval="1h", limit=50)
    close_price = float(data[-1][4])  # остання ціна

    print("[INFO] Перевіряю сигнал...")
    if simple_growth_signal(data):
        print("[SIGNAL] Сигнал на купівлю!")
        if SIMULATION_MODE:
            simulate_buy(price=close_price, quantity=QUANTITY)
        else:
            pass  # тут буде справжній buy
    else:
        # Наприклад: продай, якщо немає сигналу
        if SIMULATION_MODE:
            simulate_sell(price=close_price)

    wallet = get_wallet_status()
    print(f"[WALLET] USDT: {wallet['USDT']:.2f}, TOKEN: {wallet['TOKEN']}, Buy Price: {wallet['buy_price']}")

if __name__ == "__main__":
    init_wallet()

    while True:
        run_bot()
        time.sleep(60 * 60)  # кожну годину
