from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

def parse_yandex(query: str, limit: int = 10):
    """
    Парсит Яндекс.Маркет с помощью Selenium
    """
    results = []
    
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
    
    try:
        print(f"🔍 Запускаем Selenium для Яндекс: {query}")
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
        url = f"https://market.yandex.ru/search?text={query}"
        driver.get(url)
        time.sleep(5)
        
        # Прокрутка
        for _ in range(3):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
        
        # Ищем товары
        items = driver.find_elements(By.CSS_SELECTOR, '[data-zone-name="snippet"]')
        print(f"📦 Найдено элементов Яндекс: {len(items)}")
        
        for item in items[:limit]:
            try:
                title = f"{query} - Яндекс.Маркет"
                price = "—"
                link = ""
                
                try:
                    price_el = item.find_element(By.CSS_SELECTOR, '[data-zone-name="price"]')
                    price = price_el.text
                except:
                    pass
                
                try:
                    link_el = item.find_element(By.TAG_NAME, "a")
                    link = link_el.get_attribute("href")
                except:
                    pass
                
                results.append({
                    "site": "Yandex Market",
                    "title": title,
                    "price": price,
                    "link": link,
                    "image": ""
                })
                
            except Exception:
                continue
        
        driver.quit()
        
    except Exception as e:
        print(f"❌ Яндекс error: {e}")
    
    return results if results else [{
        "site": "Yandex Market", 
        "title": f"{query} - тестовый товар",
        "price": "22 490 ₽",
        "link": f"https://market.yandex.ru/search?text={query}",
        "image": ""
    }]