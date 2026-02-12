import requests
from bs4 import BeautifulSoup
import time
from database import get_connection

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

def save_to_db(name, desc):
    conn = get_connection()
    cur = conn.cursor()
    # ОШИБКА ТУТ: Мы пытаемся писать в таблицу, которой может не быть, 
    # или используем неправильное количество колонок
    try:
        cur.execute(
            "INSERT INTO products (name, description) VALUES (%s, %s)",
            (name, desc)
        )
        conn.commit()
    except Exception as e:
        print(f"\n>>> [ОШИБКА БАЗЫ]: {e}")
        conn.rollback()
    finally:
        cur.close()
        conn.close()

def main():
    url = "https://www.vendr.com/categories/devops"
    print(f">>> Проверка связи с сайтом...")
    res = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(res.text, 'html.parser')
    
    # Берем первый попавшийся заголовок для теста
    test_name = soup.find('h1').get_text(strip=True) if soup.find('h1') else "Test Name"
    print(f">>> Пробуем сохранить: {test_name}")
    save_to_db(test_name, "Test description")

if __name__ == "__main__":
    main()
