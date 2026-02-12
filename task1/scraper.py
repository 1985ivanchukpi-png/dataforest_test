import requests
from bs4 import BeautifulSoup
import time

def fetch_page(url):
    print(f">>> [День 2] Попытка обхода защиты для: {url}")
    
    # Имитируем реальный браузер
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            print(">>> УСПЕХ! Сайт принял нас за человека.")
            return response.text
        else:
            print(f">>> ОШИБКА: Сервер всё еще сопротивляется (Код {response.status_code})")
            return None
    except Exception as e:
        print(f">>> КРИТИЧЕСКАЯ ОШИБКА: {e}")
        return None

def parse_names(html):
    if not html:
        return
    
    soup = BeautifulSoup(html, 'html.parser')
    # Пробуем найти заголовки продуктов (это черновик, селекторы могут не сработать с первого раза)
    # На Vendr обычно продукты лежат в тегах h3 или ссылках
    products = soup.find_all(['h3', 'h2'], limit=5)
    
    if not products:
        print(">>> Данные не найдены. Возможно, изменились селекторы.")
        return

    print("\n--- Найденные продукты (тестовый список): ---")
    for i, prod in enumerate(products, 1):
        name = prod.get_text(strip=True)
        print(f"{i}. {name}")

if __name__ == "__main__":
    test_url = "https://www.vendr.com/categories/devops"
    html_content = fetch_page(test_url)
    parse_names(html_content)
