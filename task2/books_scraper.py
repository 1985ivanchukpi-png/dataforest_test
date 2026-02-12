import requests
from bs4 import BeautifulSoup
import time

# Базовый URL для пагинации
BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"

def scrape_books(max_pages=2):
    all_books = []
    
    for page in range(1, max_pages + 1):
        url = BASE_URL.format(page)
        print(f">>> Парсим страницу {page}: {url}")
        
        try:
            # Тут защита не нужна, сайт специально для тестов, но headers — хорошая привычка
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code != 200:
                print(f"!!! Не удалось загрузить страницу {page}")
                break
                
            soup = BeautifulSoup(response.text, 'html.parser')
            books = soup.find_all('article', class_='product_pod')
            
            for book in books:
                # Извлекаем данные
                title = book.h3.a['title'] # Полное название из атрибута title
                price = book.find('p', class_='price_color').get_text(strip=True)
                availability = book.find('p', class_='instock availability').get_text(strip=True)
                
                all_books.append({
                    'title': title,
                    'price': price,
                    'availability': availability
                })
            
            time.sleep(1) # Вежливая пауза
            
        except Exception as e:
            print(f"!!! Ошибка на странице {page}: {e}")
            break
            
    return all_books

if __name__ == "__main__":
    print(">>> Запуск Task 2: Сбор данных о книгах...")
    results = scrape_books(max_pages=2)
    
    print(f"\n--- ИТОГО: Собрано {len(results)} книг ---")
    print("--- Примеры данных (первые 5): ---")
    for i, book in enumerate(results[:5], 1):
        print(f"{i}. {book['title']} | {book['price']} | {book['availability']}")
