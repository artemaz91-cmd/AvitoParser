from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import time
import random
import json


options = Options()
options.add_argument('--disable-blink-features=AutomationControlled')
options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36')
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)

driver = webdriver.Chrome(options=options)
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")


url = "https://www.avito.ru/moskovskaya_oblast/doma_dachi_kottedzhi/prodam-ASgBAgICAUSUA9AQ?q=коттедж+без+ремонта"
driver.get(url)


WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "[data-marker='item']"))
)

time.sleep(random.uniform(3, 7))
soup = BeautifulSoup(driver.page_source, 'html.parser')

items = soup.find_all('div', attrs={'data-marker': 'item'})
results = []

for item in items[:10]:
    title_tag = item.find('h3', attrs={'itemprop': 'name'})
    title = title_tag.text.strip() if title_tag else 'Нет названия'

    price_tag = item.find('meta', attrs={'itemprop': 'price'})
    price = price_tag.get('content', 'Цена не указана') if price_tag else 'Цена не указана'

    link_tag = item.find('a', attrs={'data-marker': 'item-title'})
    link = 'https://www.avito.ru' + link_tag['href'] if link_tag else ''

    results.append({'title': title, 'price': price, 'link': link})

driver.quit()

with open('results.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(f"✅ Найдено {len(results)} объявлений, сохранены в results.json")