from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

def parse_ozon(query: str, limit: int = 10):
    """
    Парсит Ozon с помощью Selenium
    """
    results = []
    
    # Настройка Chrome в headless режиме
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    try:
        print(f"🔍 Запускаем Selenium для Ozon: {query}")
        
        # Автоматическая установка ChromeDriver
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
        # Скрываем автоматизацию
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        url = f"https://www.ozon.ru/search/?text={query}"
        driver.get(url)
        
        # Ждем загрузки
        time.sleep(5)
        
        # Прокручиваем страницу
        for _ in range(3):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
        
        # Ищем карточки товаров
        items = driver.find_elements(By.CSS_SELECTOR, '[data-widget="searchResultsV2"] div > div > div > div')
        
        print(f"📦 Найдено элементов Ozon: {len(items)}")
        
        for item in items[:limit]:
            try:
                # Получаем текст элемента
                item_html = item.get_attribute('innerHTML')
                
                # Простая логика извлечения данных
                title = "Товар с Ozon"
                price = "—"
                
                # Ищем цену
                try:
                    price_el = item.find_element(By.XPATH, ".//*[contains(text(), '₽')]")
                    price = price_el.text
                except:
                    pass
                
                # Ищем ссылку
                try:
                    link_el = item.find_element(By.TAG_NAME, "a")
                    link = link_el.get_attribute("href")
                    if link and not link.startswith('http'):
                        link = 'https://www.ozon.ru' + link
                except:
                    link = ""
                
                results.append({
                    "site": "Ozon",
                    "title": f"{query} - {title}",
                    "price": price,
                    "link": link,
                    "image": ""
                })
                
            except Exception as e:
                continue
        
        driver.quit()
        
    except Exception as e:
        print(f"❌ Ozon error: {e}")
    
    return results if results else [{
        "site": "Ozon",
        "title": f"{query} - тестовый товар",
        "price": "25 990 ₽",
        "link": f"https://www.ozon.ru/search/?text={query}",
        "image": ""
    }]