import yfinance as yf

def fetch_ticker(symbol, period= "3mo", interval="1d"):
    
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(period = period, interval= interval)

        if df.empty:
            return None
        
        df = df[["Open", "High", "Low", "Close", "Volume"]]
        df.index = df.index.tz_localize(None)
        return df
    
    except Exception as e:
        print(f"[ERROR] {symbol} :{e}")
        return None
       
def fetch_watchlist(symbols, period="3mo", interval="1d"):
    results = {}

    for symbol in symbols:
        df = fetch_ticker(symbol, period, interval)

        if df is not None:
            print(f"[OK] {symbol}- {len(df)}rows")
            results[symbol] = df
        else:
            print(f"[SKIP] {symbol}")

    return results

if __name__ == "__main__":
    data = fetch_watchlist(["AAPL", "MSFT", "INFY"], period="3mo", interval="1d")

    for symbol,df in data.items():
        print(f"\n---{symbol}---")
        print(df.tail(3))