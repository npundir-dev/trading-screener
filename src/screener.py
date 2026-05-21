from .indicators import add_indicators
from .fetcher import fetch_watchlist

def get_latest(df):
    return df.iloc[-1].to_dict()

def _passes_filters(latest, filters):
    if "rsi_below" in filters:
            if latest["RSI"] > filters["rsi_below"]:
                return False
            
    if "rsi_above" in filters:
        if latest["RSI"] < filters["rsi_above"]:
            return False
            

    if "above_ma50" in filters:
        if latest["Close"] < latest["MA50"]:
            return False

    if "above_ma200" in filters:
        if latest["Close"] < latest["MA200"]:
            return False

    if "volume_spike" in filters:
        if latest["VolumeSpikeRatio"] > filters["volume_spike"]:
            return False
        
    return True

def screen_watchlist(watchlist_data, filters):
    passed = []

    for symbol, df in watchlist_data.items():
        data = add_indicators(df)
        latest = get_latest(data)

        if _passes_filters(latest, filters):
            passed.append({
                "Symbol": symbol,
                "Close": round(latest["Close"], 2),
                "RSI": round(latest["RSI"], 2),
                "MA50": round(latest["MA50"], 2),
                "MA200": round(latest["MA200"], 2),
                "VolumeSpikeRatio": round(latest["VolumeSpikeRatio"], 2)
            })

    return passed


if __name__ == "__main__":
    watchlist = fetch_watchlist(["AAPL", "MSFT", "INFY", "TSLA", "NVDA"],
                                period="1y", interval="1d")

    filters = {"rsi_above": 70, "above_ma50": True}

    results = screen_watchlist(watchlist, filters)

    for r in results:
        print(r)