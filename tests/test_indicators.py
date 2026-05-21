import pandas as pd
import numpy as np
import pytest
from src.indicators import add_indicators

def make_fake_df(n=60):
    np.random.seed(42)  # Keep random components stable if any are used
    
    close_prices = np.linspace(100, 200, n)
    
    data = {
        "Open": close_prices - 1,
        "High": close_prices + 2,
        "Low": close_prices - 2,
        "Close": close_prices,
        "Volume": np.random.randint(1000, 5000, size=n)
    }
    
    dates = pd.date_range(start="2026-01-01", periods=n, freq="D")
    return pd.DataFrame(data, index=dates)

def test_columns_added():
    df = make_fake_df(250)  # Using 250 rows to ensure enough data for MA200
    result_df = add_indicators(df)
    
    expected_columns = ["MA50", "MA200", "RSI", "VolumeMA20", "VolumeSpikeRatio"]
    for col in expected_columns:
        assert col in result_df.columns, f"Expected column '{col}' missing from DataFrame"

def test_rsi_range():
    df = make_fake_df(100)
    result_df = add_indicators(df)
    
    rsi_clean = result_df["RSI"].dropna()
    
    assert not rsi_clean.empty, "RSI column contains only NaN values"
    assert rsi_clean.min() >= 0, f"RSI minimum fell below 0: {rsi_clean.min()}"
    assert rsi_clean.max() <= 100, f"RSI maximum exceeded 100: {rsi_clean.max()}"

def test_ma50_less_than_ma200_on_rising_prices():
    df = make_fake_df(250)  # Needs to be > 200 rows so MA200 isn't entirely NaN
    result_df = add_indicators(df)
    
    last_row = result_df.iloc[-1]
    
    assert not pd.isna(last_row["MA50"]), "MA50 on the last row is NaN"
    assert not pd.isna(last_row["MA200"]), "MA200 on the last row is NaN"
    
    assert last_row["MA50"] > last_row["MA200"], f"Expected MA50 ({last_row['MA50']}) to be greater than MA200 ({last_row['MA200']}) on rising prices"