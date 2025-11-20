import requests
import schedule
import time

URLS_TO_CHECK = [
    "https://pzem.ru",
    "https://pzem.kz",
    "https://avtor-arberi.ru",
    "https://akadem-dom.ru",
    "https://fabulabrand.ru",
    "https://askent.ru",
]

CHECK_INTERVAL_MINUTES = 10
TELEGRAM_BOT_TOKEN = "7654392480:AAGmKkJDPcj86icCp_UrOO01fYW2fyRWSAY"
TELEGRAM_CHAT_ID = "8031908611"

def check_websites():
    for url in URLS_TO_CHECK:
        try:
            response = requests.get(url, timeout=10)
            if response.status_code != 200:
                send_telegram_message(f"🚨 Сайт <b>{url}</b> недоступен! Код ответа: {response.status_code}")
            else:
                print(f"✅ {url} доступен ({response.status_code})")
        except Exception as e:
            send_telegram_message(f"⚠️ Ошибка при проверке сайта <b>{url}</b>: {e}")

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        response = requests.post(url, json=payload)
        if response.status_code != 200:
            print(f"❌ Ошибка при отправке в Telegram: {response.text}")
    except Exception as e:
        print(f"❌ Ошибка при отправке в Telegram: {e}")

schedule.every(CHECK_INTERVAL_MINUTES).minutes.do(check_websites)

print("🤖 Бот запущен. Проверка всех сайтов каждые 10 минут.")
check_websites() 

while True:
    schedule.run_pending()
    time.sleep(1)