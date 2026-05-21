from tabulate import tabulate
import os
import pandas as pd
from datetime import datetime

def print_results(results):
    if not results:
        print("No stocks passed the filter.")
    else:
        print(tabulate(results, headers= "keys", tablefmt= "rounded_outline"))

def save_results(results, output_dir="results"):
    os.makedirs(output_dir, exist_ok=True)

    filename = f"screen_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    filepath = os.path.join(output_dir, filename)    

    df = pd.DataFrame(results)
    df.to_csv(filename, index=False)
    print(f"[SAVED] {output_dir}/{filename}")

if __name__ == "__main__":
    from fetcher import fetch_watchlist
    from indicators import add_indicators
    from screener import screen_watchlist

    watchlist = fetch_watchlist(["AAPL", "MSFT", "INFY", "TSLA", "NVDA"],
                                period="1y", interval="1d")

    filters = {"rsi_above": 70, "above_ma50": True}
    results = screen_watchlist(watchlist, filters)

    print_results(results)
    save_results(results)