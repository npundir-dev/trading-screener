import yfinance as yf

def add_indicators(df):
    df ["MA50"] = df["Close"].rolling(window=50).mean()
    df ["MA200"] = df["Close"].rolling(window=200).mean()

    df["VolumeMA20"] = df["Volume"].rolling(window=20).mean()
    df["VolumeSpikeRatio"] = df["Volume"] / df["VolumeMA20"]

    delta = df["Close"].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window=14).mean()
    avg_loss = loss.rolling(window=14).mean()

    rs = avg_gain / avg_loss
    df["RSI"] = 100 - (100 / (1 + rs))

    df = df[["Close", "MA50", "MA200", "RSI", "VolumeMA20", "VolumeSpikeRatio"]]
    return df

if __name__ == "__main__":
    from fetcher import fetch_ticker

    df = fetch_ticker("AAPL", period="1y", interval="1d")
    df = add_indicators(df)
    print(df[["Close", "MA50", "MA200", "RSI", "VolumeSpikeRatio"]].tail(5))