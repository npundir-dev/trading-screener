# Trading Screener Tool

A command-line tool that fetches live stock data, screens tickers against user-defined technical criteria, and sends real-time alerts via Telegram and WhatsApp.

---

## Features

- Live OHLCV data fetching via `yfinance` — no API key required
- Technical indicators: RSI, 50-day MA, 200-day MA, volume spike ratio
- Composable AND filters — stocks must pass all conditions to trigger an alert
- Clean terminal table output via `tabulate`
- Timestamped CSV export of every screen run
- Real-time alerts via Telegram bot and WhatsApp (Twilio)
- One-time run or scheduled mode (every N minutes)
- Config-driven — change watchlist and filters in `config.yaml`, no code changes needed

---

## Tech Stack

| Layer | Library |

| Data | `yfinance`, `pandas` |
| Indicators | `pandas` (manual RSI, MA, volume spike) |
| CLI | `argparse` |
| Scheduling | `schedule` |
| Alerts | `python-telegram-bot`, `twilio` |
| Config | `pyyaml` |
| Output | `tabulate`, CSV via pandas |
| Testing | `pytest` |

---

## Setup

**1. Clone the repository**

```bash
git clone https://github.com/yourusername/trading-screener.git
cd trading-screener
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Create a `.env` file in the project root**

```
TELEGRAM_BOT_TOKEN=your_token_from_botfather
TELEGRAM_CHAT_ID=your_chat_id

TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
TWILIO_WHATSAPP_TO=whatsapp:+91XXXXXXXXXX
```

**5. Configure your watchlist and filters in `config.yaml`**

```yaml
watchlist:
  - AAPL
  - MSFT
  - INFY
  - TSLA
  - NVDA

filters:
  rsi_above: 70
  above_ma50: true

period: "1y"
interval: "1d"

alerts:
  channels:
    - telegram
    - whatsapp
```

---

## Usage

**Run a one-time screen using `config.yaml`**

```bash
python3 screener.py run
```

**Run with a custom watchlist file**

```bash
python3 screener.py run --watchlist tickers.txt
```

**Run on a schedule every N minutes**

```bash
python3 screener.py run --schedule 30
```

---

## Project Structure

```
trading-screener/
├── screener.py          # CLI entry point
├── config.yaml          # Watchlist and filter settings
├── tickers.txt          # Optional custom watchlist
├── requirements.txt
├── .env                 # Secrets — never committed
├── .gitignore
├── results/             # Auto-created, stores CSV outputs
├── src/
│   ├── fetcher.py       # yfinance data fetching
│   ├── indicators.py    # RSI, MA, volume calculations
│   ├── screener.py      # Filter logic
│   ├── alerts.py        # Telegram + WhatsApp alerts
│   └── reporter.py      # Table output + CSV export
└── tests/
    └── test_indicators.py
```

---

## Sample Output

```
[OK] AAPL — 251 rows
[OK] MSFT — 252 rows
[OK] INFY — 251 rows
[OK] TSLA — 251 rows
[OK] NVDA — 251 rows

╭──────────┬─────────┬───────┬────────┬─────────┬────────────────────╮
│ Symbol   │   Close │   RSI │   MA50 │   MA200 │   VolumeSpikeRatio │
├──────────┼─────────┼───────┼────────┼─────────┼────────────────────┤
│ AAPL     │  302.25 │ 84.81 │ 268.40 │  260.09 │               0.80 │
╰──────────┴─────────┴───────┴────────┴─────────┴────────────────────╯

[SAVED] results/screen_results_20260521_122543.csv

🔔 Trading Screener Alert — 2026-05-21 12:25
✅ AAPL | Close: 302.25 | RSI: 84.81 | MA50: 268.40 | VolSpike: 0.80
1 stock passed the filter.

[TELEGRAM OK]
[WHATSAPP OK]
```

---

## Running Tests

```bash
pytest tests/
```

---

## Notes

- RSI above 70 indicates overbought conditions. RSI below 30 indicates oversold.
- MA50 > MA200 (golden cross) is a common bullish signal.
- Volume spike ratio above 2.0 means today's volume is 2x the 20-day average — unusual activity.
- Results CSV files are saved with timestamps so no run overwrites another.
- The Twilio WhatsApp sandbox is sufficient for personal use and client demos. Upgrade to a paid number for production deployment.
