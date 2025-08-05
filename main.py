from selenium import webdriver
# from selenium.webdriver import Keys
# #Библиотека, которая позволяет вводить данные на сайт с клавиатуры
from selenium.webdriver.common.by import By
#Библиотека с поиском элементов на сайте
import time
#С помощью time мы можем делать задержки в программе
import csv

from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options

# Настройки для Selenium с Firefox
gecko_driver_path = "/snap/bin/geckodriver"  # Укажите путь к geckodriver
service = Service(gecko_driver_path)
options = Options()
options.add_argument("--headless")  # Запуск в фоновом режиме (без открытия браузера)

#Если мы работаем с Firefox
browser = webdriver.Firefox(service=service, options=options)

url = "https://www.divan.ru/category/svet"
browser.get(url)
time.sleep(3)

assert "Divan.ru" in browser.title
browser.save_screenshot("divan_start_page.png")
print(browser.title)

lights = browser.find_elements(By.CSS_SELECTOR, 'div.lsooF')

parsed_data = []

for light in lights:
    try:
        item = light.find_element(By.CSS_SELECTOR, 'a.ui-GPFV8')
        name = item.text
        link = item.get_attribute('href')

        price_text = light.find_element(By.CSS_SELECTOR, 'span[data-testid="price"]').text.split('руб.')[0].strip()
        price = int(price_text.replace(' ', '').strip())

    except Exception as e:
        print(f"Произошла ошибка при парсинге: {e}")
        continue

    parsed_data.append([name, price, link])

browser.quit()

with open("divan.csv", 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Название товара', 'Цена', 'Ссылка'])
    writer.writerows(parsed_data)

