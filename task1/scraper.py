import requests
from bs4 import BeautifulSoup
import time
from database import get_connection

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

def save_to_db(name, category, desc):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO products (name, category, description) VALUES (%s, %s, %s)",
            (name, category, desc)
        )
        conn.commit()
        print(f">>> [DB SUCCESS] Saved: {name}")
    except Exception as e:
        print(f">>> [DB ERROR] {e}")
        conn.rollback()
    finally:
        cur.close()
        conn.close()

def main():
    url = "https://www.vendr.com/categories/devops"
    print(f">>> Запуск Task 1 з активованим оточенням...")
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            products = soup.find_all(['h3', 'h2'], limit=3)
            for prod in products:
                name = prod.get_text(strip=True)
                if len(name) > 3 and "Categories" not in name:
                    save_to_db(name, "DevOps", "Verified product from Vendr")
        else:
            print(f">>> Помилка доступу: {response.status_code}")
    except Exception as e:
        print(f">>> Помилка: {e}")

if __name__ == "__main__":
    main()
