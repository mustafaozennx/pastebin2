import os
from flask import Flask, redirect
from telegram import Bot

app = Flask(__name__)

bot_token = os.getenv('8051333385:AAF490Rl9-CBJ-Tw5cfIB5PfvUkzVG4uFVc')
chat_id = os.getenv('6438612027')

bot = Bot(token=bot_token)

@app.route('/link')
def link_clicked():
    bot.send_message(chat_id=chat_id, text="Birisi Pastebin linkinize tıkladı!")
    return redirect("https://pastebin.com/raw/EDJNBhmH")

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
