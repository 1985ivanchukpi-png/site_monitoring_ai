import requests
import time

SITES = ["https://google.com", "https://github.com"]
CHECK_INTERVAL = 60

def check_sites():
    print("Запуск мониторинга...")
    for site in SITES:
        try:
            response = requests.get(site, timeout=10)
            print(f"Сайт {site} доступен. Статус: {response.status_code}")
        except Exception as e:
            print(f"Ошибка при проверке {site}: {e}")

if __name__ == "__main__":
    while True:
        check_sites()
        time.sleep(CHECK_INTERVAL)
