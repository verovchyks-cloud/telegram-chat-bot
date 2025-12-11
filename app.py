from flask import Flask, request, jsonify
from flask_cors import CORS
from telegram import Bot

app = Flask(__name__)
CORS(app)  # Дозволяємо запити з будь-якого сайту

# Встав свій токен бота
BOT_TOKEN = "8350241657:AAEZwyeuzmqlJaSxuHW8W6VxYWyXsGF1Wr0"

# Встав свій chat_id
CHAT_ID = "8148981775"

bot = Bot(token=BOT_TOKEN)

@app.route("/send_message", methods=["POST"])
def send_message():
    data = request.json
    message = data.get("message")
    if not message:
        return jsonify({"status": "error", "message": "No message"}), 400
    try:
        bot.send_message(chat_id=CHAT_ID, text=message)
        print(f"Повідомлення відправлено: {message}")  # для перевірки в терміналі
        return jsonify({"status": "ok"}), 200
    except Exception as e:
        print(f"Помилка при відправці: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)  # локальний сервер
