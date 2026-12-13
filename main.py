
from flask import Flask, request
import os
import requests

app = Flask(__name__)

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}/"

def send(chat_id, message):
    requests.post(API + "sendMessage", json={
        "chat_id": chat_id,
        "text": message
    }, timeout=15)

@app.route("/")
def home():
    return "Faka FF Like Bot Online!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json or {}
    message = data.get("message", {})
    if not message:
        return "OK"

    chat_id = message["chat"]["id"]
    text = message.get("text", "").strip()

    if text == "/start":
        send(chat_id, "🔥 FAKA FF LIKE BOT\n\n/like UID\n/cek\n/credits")

    elif text.startswith("/like"):
        parts = text.split()
        if len(parts) != 2:
            send(chat_id, "Gunakan: /like UID")
        else:
            uid = parts[1]
            if not uid.isdigit() or not 5 <= len(uid) <= 15:
                send(chat_id, "❌ UID tidak valid.")
            else:
                send(chat_id, "✅ UID diterima: " + uid +
                     "\n⚠️ Layanan like belum terhubung.")

    elif text == "/cek":
        send(chat_id, "Belum ada pengiriman like aktif.")

    elif text == "/credits":
        send(chat_id, "💎 Credits: 0")

    else:
        send(chat_id, "Perintah tidak dikenal. Ketik /start")

    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0",
            port=int(os.environ.get("PORT", 10000)))
          
