import os
import time
import threading
import requests
from flask import Flask

TOKEN = "8627170224:AAGf_wJr5y4DMt2eX9dWbuvg5Urp-ICuCaQ"
URL = f"https://api.telegram.org/bot{TOKEN}"

# Simple web server to keep Render active
app = Flask(__name__)

@app.route("/")
def home():
    return "Doc Saver Bot is active!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

def send_message(chat_id, text):
    requests.post(f"{URL}/sendMessage", json={"chat_id": chat_id, "text": text})

def telegram_bot():
    offset = 0
    while True:
        try:
            response = requests.get(f"{URL}/getUpdates", params={"offset": offset, "timeout": 30}, timeout=40)
            data = response.json()
            if data.get("ok"):
                for result in data.get("result", []):
                    offset = result["update_id"] + 1
                    if "message" in result:
                        chat_id = result["message"]["chat"]["id"]
                        text = result["message"].get("text", "")
                        if text == "/start":
                            send_message(chat_id, "Hello! Doc Saver is online and ready.")
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(5)

if __name__ == "__main__":
    # Run Flask in the background to satisfy Render's port requirement
    threading.Thread(target=run_flask).start()
    # Run the Telegram bot listening loop
    telegram_bot()
