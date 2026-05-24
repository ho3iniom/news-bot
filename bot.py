from flask import Flask
import os
import threading

app = Flask(__name__)

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = "@your_channel"

@app.route("/")
def home():
    return "Bot is running"

def run_bot():
    while True:
        print("Bot alive")
        import time
        time.sleep(60)

if __name__ == "__main__":
    t = threading.Thread(target=run_bot)
    t.start()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
