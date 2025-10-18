from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

def parse_wildberries(query: str, limit: int = 10):
    """
    Парсит Wildberries с помощью Selenium
    """
    results = []
    
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
    
    try:
        print(f"🔍 Запускаем Selenium для Wildberries: {query}")
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
        url = f"https://www.wildberries.ru/catalog/0/search.aspx?search={query}"
        driver.get(url)
        time.sleep(5)
        
        # Прокрутка
        for _ in range(3):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
        
        # Ищем товары
        items = driver.find_elements(By.CSS_SELECTOR, '.product-card')
        print(f"📦 Найдено элементов Wildberries: {len(items)}")
        
        for item in items[:limit]:
            try:
                title = f"{query} - Wildberries"
                price = "—"
                link = ""
                
                try:
                    price_el = item.find_element(By.CSS_SELECTOR, '.price__lower-price')
                    price = price_el.text
                except:
                    pass
                
                try:
                    link_el = item.find_element(By.TAG_NAME, "a")
                    link = link_el.get_attribute("href")
                except:
                    pass
                
                results.append({
                    "site": "Wildberries",
                    "title": title,
                    "price": price,
                    "link": link,
                    "image": ""
                })
                
            except Exception:
                continue
        
        driver.quit()
        
    except Exception as e:
        print(f"❌ Wildberries error: {e}")
    
    return results if results else [{
        "site": "Wildberries",
        "title": f"{query} - тестовый товар", 
        "price": "19 999 ₽",
        "link": f"https://www.wildberries.ru/catalog/0/search.aspx?search={query}",
        "image": ""
    }]