import telebot
import os
from flask import Flask, request

# Environment Variables থেকে তথ্য নেওয়া
USER_BOT_TOKEN = os.getenv("BOT_TOKEN")           # ইউজার ইন্টারঅ্যাকশন বট টোকেন
ADMIN_BOT_TOKEN = os.getenv("ADMIN_BOT_TOKEN")    # অ্যাডমিন বট টোকেন
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID")        # অ্যাডমিন চ্যাট আইডি

# বট অবজেক্ট তৈরি
bot = telebot.TeleBot(USER_BOT_TOKEN)
admin_bot = telebot.TeleBot(ADMIN_BOT_TOKEN)

# Flask App (Webhook এর জন্য, যাতে Web App ডেটা পাঠাতে পারে)
app = Flask(__name__)

# /start কমান্ড
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "বট অন আছে ২৪/৭ 🚀\nWithdraw করতে /withdraw কমান্ড ব্যবহার করুন।")

# ইউজার ম্যানুয়ালি কমান্ড দিলে (টেস্টের জন্য)
@bot.message_handler(commands=['withdraw'])
def manual_withdraw(message):
    sample_data = {
        "user_id": message.from_user.id,
        "telegram_name": message.from_user.first_name,
        "amount": 200,
        "binance_uid": "123456789"
    }
    send_withdraw_to_admin(sample_data)
    bot.reply_to(message, "✅ Withdraw request পাঠানো হয়েছে (টেস্ট মোড)!")

# Web App POST request থেকে Withdraw ডেটা রিসিভ
@app.route('/withdraw', methods=['POST'])
def handle_withdraw():
    data = request.json
    if not data:
        return {"status": "error", "message": "No data received"}, 400
    
    send_withdraw_to_admin(data)
    return {"status": "success", "message": "Withdraw sent to admin"}, 200

# অ্যাডমিন বট-এ মেসেজ পাঠানোর ফাংশন
def send_withdraw_to_admin(data):
    text = (
        f"💸 **Withdraw Request Received**\n"
        f"👤 User ID: `{data.get('user_id')}`\n"
        f"📛 Name: {data.get('telegram_name')}\n"
        f"💰 Amount: {data.get('amount')} BananaS31\n"
        f"🏦 Binance UID: `{data.get('binance_uid')}`"
    )
    admin_bot.send_message(ADMIN_CHAT_ID, text, parse_mode="Markdown")

# Render-এ Polling চালু রাখতে
import threading
def run_bot():
    bot.infinity_polling()

threading.Thread(target=run_bot).start()

# Render Port সেট করা (Flask এর জন্য)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)