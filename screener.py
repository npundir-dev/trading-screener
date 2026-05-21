import yaml
import schedule
import schedule
import time
import argparse
from src.fetcher import fetch_watchlist
from src.screener import screen_watchlist
from src.reporter import print_results,save_results
from src.alerts import send_alert

def load_config(path="config.yaml"):
    with open(path,"r") as f:
        return yaml.safe_load(f)
    
def load_watchlist(path):
    with open(path, "r") as f:
        return[line.strip() for line in f if line.strip()]
    
def run_screen(config, watchlist_path= None):
    if watchlist_path:
        tickers = load_watchlist(watchlist_path)
    else:
        tickers = config["watchlist"]

    watchlist_data = fetch_watchlist(tickers,period=config["period"],interval=config["interval"])

    results = screen_watchlist(watchlist_data,config["filters"])

    print_results(results)
    save_results(results)

    send_alert(results, channel=config["alerts"]["channels"])

if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Trading Screener")
    subparsers = parser.add_subparsers(dest="command")

    run_parser = subparsers.add_parser("run", help="Run the Screener")
    run_parser.add_argument("--watchlist", type=str, default=None, help="Path to a .txt file with one ticker per line")
    run_parser.add_argument("--schedule", type=int, default=None, help="Run every N minutes automatically")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()

    elif args.command == "run":
        config = load_config()

        if args.schedule:
            schedule.every(args.schedule).minutes.do(
                run_screen, config=load_config(), watchlist_path=args.watchlist
            )
            print(f"[SCHEDULED] Running every {args.schedule} minutes. Ctrl+C to stop.")
            while True:
                schedule.run_pending()
                time.sleep(1)
        else:
            run_screen(load_config(), watchlist_path=args.watchlist)