import requests
import schedule
import time

# === Настройки ===
URL_TO_CHECK = "https://pzem.ru"
CHECK_INTERVAL_MINUTES = 30
TELEGRAM_BOT_TOKEN = "7654392480:AAGmKkJDPcj86icCp_UrOO01fYW2fyRWSAY"
TELEGRAM_CHAT_ID = "8031908611"

# === Основная логика ===
def check_website():
    try:
        response = requests.get(URL_TO_CHECK, timeout=10)
        if response.status_code != 200:
            send_telegram_message(f"🚨 Сайт {URL_TO_CHECK} недоступен! Код ответа: {response.status_code}")
        else:
            print(f"✅ {URL_TO_CHECK} доступен ({response.status_code})")
    except Exception as e:
        send_telegram_message(f"⚠️ Ошибка при проверке сайта {URL_TO_CHECK}: {e}")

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
            print(f"Ошибка при отправке уведомления: {response.text}")
    except Exception as e:
        print(f"Ошибка при отправке в Telegram: {e}")

# === Планирование задачи ===
schedule.every(CHECK_INTERVAL_MINUTES).minutes.do(check_website)

print("🔍 Бот запущен. Проверка каждые 30 минут.")
check_website()  # Первая проверка сразу

while True:
    schedule.run_pending()
    time.sleep(1)




    