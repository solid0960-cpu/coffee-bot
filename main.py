from flask import Flask, request
import requests
import os

app = Flask(__name__)

# Ключи теперь берем из настроек Render, а не из кода!
GREEN_ID = os.environ.get("GREEN_ID")
GREEN_TOKEN = os.environ.get("GREEN_TOKEN")


def send_whatsapp(chat_id, text):
    url = f"https://api.green-api.com/waInstance{GREEN_ID}/sendMessage/{GREEN_TOKEN}"
    requests.post(url, json={"chatId": chat_id, "message": text})

@app.route("/", methods=["POST"])
def webhook():
    data = request.json
    print("ПРИШЛО:", data, flush=True)
    try:
        msg = data['messageData']['textMessageData']['textMessage']
        chat_id = data['senderData']['chatId']
        print("ОТПРАВЛЯЮ в", chat_id, flush=True)
        send_whatsapp(chat_id, "Привет! Я бот кофейни Алтын ☕ Меню: Латте 250, Капучино 220, Американо 180. Что хочешь?")
        print("ОТПРАВЛЕНО", flush=True)
    except Exception as e:
        print("ОШИБКА:", e, flush=True)
    
    return "ok"
def webhook():
    data = request.json
    try:
       md = data['messageData']
       if md['typeMessage'] == 'textMessage':
           msg = md['textMessageData']['textMessage']
       else:
           msg = md['extendedTextMessageData']['text']
        chat_id = data['senderData']['chatId']
        send_whatsapp(chat_id, "Привет! Я бот кофейни Алтын ☕ Меню: Латте 250, Капучино 220, Американо 180. Что хочешь?")
    except:
        pass
    
    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))