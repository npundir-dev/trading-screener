from dotenv import load_dotenv
import os
import asyncio
from telegram import Bot
from twilio.rest import Client 

load_dotenv()

async def _send_telegram(token, chat_id, message):
    async with Bot(token) as bot:
        await bot.send_message(chat_id=chat_id, text=message)

def send_telegram_alert(message):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    try:
        asyncio.run(_send_telegram(token, chat_id, message))
        print("[TELEGRAM OK]")
    except Exception as e:
        print(f"[TELEGRAM FAIL]: {e}")

def send_whatsapp_alert(message):
    account_id=os.getenv("TWILIO_ACCOUNT_SID")
    auth_token=os.getenv("TWILIO_AUTH_TOKEN")
    from_=os.getenv("TWILIO_WHATSAPP_FROM")
    to=os.getenv("TWILIO_WHATSAPP_TO")
    
    try:
        client = Client(account_id, auth_token)
        client.messages.create(from_= from_, body=message, to=to)
        print("[WHATSAPP OK]")
    except Exception as e:
        print(f"[WHATSAPP FAIL]: {e}")

def send_alert(results, channel= ("telegram", "whatsapp")):
    if not results:
        return
    
    alert_list = []
    for result in results:
        alert =(f'✅ {result["Symbol"]} | Close: {result["Close"]} | RSI: {result["RSI"]} | MA50: {result["MA50"]} | VolSpike: {result["VolumeSpikeRatio"]}')
        alert_list.append(alert)

    alert_list.append(f"\n{len(results)} stocks(s) passed the filter.")
    messgae = "\n".join(alert_list)

    print(messgae)

    if "telegram" in channel:
        send_telegram_alert(messgae) 
    if "whatsapp" in channel:
        send_whatsapp_alert(messgae)

if __name__ == "__main__":
    test_results = [
        {"Symbol": "AAPL", "Close": 300.23, "RSI": 88.43,
         "MA50": 265.97, "MA200": 258.65, "VolumeSpikeRatio": 1.13}
    ]
    send_alert(test_results, channel
               =["telegram", "whatsapp"])