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

# <div class="lsooF"><a tabindex="0" class="ui-GPFV8 qUioe ProductName ActiveProduct" href="/product/svetilnik-potolochnyj-ringa-black"><span itemprop="name">Светильник потолочный Ринга Black</span></a><link itemprop="url" href="https://www.divan.ru/product/svetilnik-potolochnyj-ringa-black"><meta itemprop="price" content="3990"><meta itemprop="priceCurrency" content="RUB"><link itemprop="availability" href="http://schema.org/InStock"><div class="pY3d2"><div class="q5Uds fxA6s"><span class="ui-LD-ZU KIkOH" data-testid="price">3990<span class="ui-i5wwi ui-VDyJR ui-VWOa-">руб.</span></span></div></div><a tabindex="0" class="ui-GPFV8 qBcjW" href="/product/svetilnik-potolochnyj-ringa-black"><div class="Dms7X"><div class="pHqU8"><div class="sLbWI" style="width: 12px; height: 14px;"><div class="Pk6w8 j17Kr"><img loading="lazy" decoding="async" src="/images/credit/ru/yandex_split_mini.png" class="c9h0M SwU51" width="12" height="14" alt=""></div></div><span class="ui-LD-ZU kbFV_" data-testid="price">998<span class="ui-i5wwi ui-VDyJR ui-VWOa-">руб.</span></span></div><div>В Cплит</div></div></a><div class=""></div></div>
#
# <a tabindex="0" class="ui-GPFV8 qUioe ProductName ActiveProduct" href="/product/svetilnik-potolochnyj-ringa-black"><span itemprop="name">Светильник потолочный Ринга Black</span></a>

# print(lights)

#
# <div itemprop="itemListElement" itemscope="" itemtype="https://schema.org/Offer" data-testid="product-card" class="_Ud0k U4KZV"><div class="X68VV"></div><div class="WdR1o"><div class="Yksws"><div class="tXEF6 vlOIU"><a target="_self" tabindex="0" class="ui-GPFV8 XGLam" href="/product/podvesnoj-svetilnik-ferum-orange"><div class="GtlTm"><div class="kdx4N"><div class="swiper swiper-initialized swiper-horizontal ui-mEGhH L9GTY ui-oZpqk swiper-backface-hidden"><div class="swiper-wrapper"><div class="swiper-slide swiper-slide-active t8IPa" data-swiper-slide-index="0" style="width: 349px;"><div class="Pk6w8"><img loading="eager" decoding="auto" src="https://cdn0.divan.ru/img/v1/PvDuZJ-4RdYhN7wr1n44P-mH-Ey_rOx4-Z-aovHR-ys/pd:0:0:0:0/rs:fit:424:276:1:1:ce:0:0/g:ce:0:0/bg:f5f3f1/q:85/czM6Ly9kaXZhbi9wcm9kdWN0LzU1MzQyOTkuanBn.jpg" class="c9h0M" alt="Подвесной светильник Ферум Orange" itemprop="image"></div></div><div class="swiper-slide swiper-slide-next t8IPa" data-swiper-slide-index="1" style="width: 349px;"><div class="Pk6w8"><img loading="lazy" decoding="async" src="https://cdn0.divan.ru/img/v1/HEzO7ymI4C6zKMxWCNmlJNM388kP4tdPftsZDWswIxU/pd:0:0:0:0/rs:fill:424:276:1:1:ce:0:0/g:ce:0:0/bg:f5f3f1/q:85/czM6Ly9kaXZhbi9wcm9kdWN0LzU1NDUzNjkuanBn.jpg" class="c9h0M" alt="Подвесной светильник Ферум Orange" itemprop="image"></div></div><div class="swiper-slide t8IPa" data-swiper-slide-index="2" style="width: 349px;"><div class="Pk6w8"><img loading="lazy" decoding="async" src="https://cdn0.divan.ru/img/v1/nSo-yY4NfJnLhnSGuQ6YSHVHUxKZTmzBcpOz-ImTj1A/pd:0:0:0:0/rs:fit:424:276:1:1:ce:0:0/g:ce:0:0/bg:f5f3f1/q:85/czM6Ly9kaXZhbi9wcm9kdWN0LzU1MzQzMDAuanBn.jpg" class="c9h0M" alt="Подвесной светильник Ферум Orange" itemprop="image"></div></div></div></div><div class="ui-QzAzy"></div></div></div></a></div><div class="uKIho"><span class="ecsWx"><svg class="ui-RETJ1 N_fxA" width="23" height="22" viewBox="0 0 23 22" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M6.64623 1C3.17925 1 1 4.07081 1 6.54724C1 11.9954 7.14151 17.0473 11.5 20.2171C15.8585 17.0473 22 11.9954 22 6.54724C22 4.07081 19.8208 1 16.3538 1C14.3726 1 12.6887 2.58495 11.5 4.07081C10.2123 2.58495 8.62736 1 6.64623 1Z" stroke-width="1.5" stroke-miterlimit="10"></path></svg></span></div><a tabindex="0" class="ui-GPFV8 Izgj9" href="/product/podvesnoj-svetilnik-ferum-orange"><div class="Dms7X lDK5F UObMW"><div class="pHqU8"><div class="sLbWI" style="width:12px;height:14px"><div class="Pk6w8 j17Kr"><img loading="lazy" decoding="async" src="/images/credit/ru/yandex_split_mini.png" class="c9h0M SwU51" width="12" height="14" alt=""></div></div><span class="ui-LD-ZU kbFV_" data-testid="price">1248<span class="ui-i5wwi ui-VDyJR ui-VWOa-">руб.</span></span></div><div>В Cплит</div></div></a><div class="bFbDr"><a tabindex="0" class="ui-GPFV8 xrBEZ" href="/product/podvesnoj-svetilnik-ferum-orange"></a><a tabindex="0" class="ui-GPFV8 E9PAN" href="/product/podvesnoj-svetilnik-ferum-orange"><div class="CyvOH ShZKm"><div class="XE_1V"><div class="Pk6w8 fVIOf"><img loading="lazy" decoding="async" src="https://cdn0.divan.ru/img/v1/d-MlWAOA0Lm-kx10VUT-U4IKKbWVSkKIqlBH5tHfA5Y/rs:fit:1920:1440:0:0/g:ce:0:0/bg:ffffff/q:80/czM6Ly9kaXZhbi90YWdfbmV3LzE1NzI0MzIuc3Zn.svg" class="c9h0M"></div></div></div></a></div></div><div class="lsooF"><a tabindex="0" class="ui-GPFV8 qUioe ProductName ActiveProduct" href="/product/podvesnoj-svetilnik-ferum-orange"><span itemprop="name">Подвесной светильник Ферум Orange</span></a><link itemprop="url" href="https://www.divan.ru/product/podvesnoj-svetilnik-ferum-orange"><meta itemprop="price" content="4990"><meta itemprop="priceCurrency" content="RUB"><link itemprop="availability" href="http://schema.org/InStock"><div class="pY3d2"><div class="q5Uds fxA6s"><span class="ui-LD-ZU KIkOH" data-testid="price">4990<span class="ui-i5wwi ui-VDyJR ui-VWOa-">руб.</span></span></div></div><a tabindex="0" class="ui-GPFV8 qBcjW" href="/product/podvesnoj-svetilnik-ferum-orange"><div class="Dms7X"><div class="pHqU8"><div class="sLbWI" style="width:12px;height:14px"><div class="Pk6w8 j17Kr"><img loading="lazy" decoding="async" src="/images/credit/ru/yandex_split_mini.png" class="c9h0M SwU51" width="12" height="14" alt=""></div></div><span class="ui-LD-ZU kbFV_" data-testid="price">1248<span class="ui-i5wwi ui-VDyJR ui-VWOa-">руб.</span></span></div><div>В Cплит</div></div></a><div class=""></div></div><div data-testid="product-card-2" class="MR0w9"><div class="mEvsh"><div class="nfZ4w"><ul class="Nmv4q"><li class="aoJQe"><span class="u0pek Specifications">Размеры (ДхШхВ)</span><div class="xTkgr"></div><span class="vdukP pwHtE">40 x 40 x 145 см</span></li></ul></div></div><div data-testid="buy-button" class="Qi9vW Brg85"><a class="eV6Bf add-to-card BuyButton" href="/product/podvesnoj-svetilnik-ferum-orange">Купить</a></div><div class="Qzx5W"><a tabindex="0" class="ui-GPFV8 ui-TupxX ui-IZb9T e11uu" href="/product/podvesnoj-svetilnik-ferum-orange">Подробнее о товаре</a></div></div></div></div>

parsed_data = []

for light in lights:
    try:
        item = light.find_element(By.CSS_SELECTOR, 'a.ui-GPFV8')
        name = item.text
        link = item.get_attribute('href')
        price = light.find_element(By.CSS_SELECTOR, 'span.KIkOH').text

        # < span
        #
        #
        # class ="ui-LD-ZU KIkOH" data-testid="price" > 4990 < span class ="ui-i5wwi ui-VDyJR ui-VWOa-" > руб.< / span > < / span >

    except Exception as e:
        print(f"Произошла ошибка при парсинге: {e}")
        continue

    parsed_data.append([name, price, link])

browser.quit()

with open("divan.csv", 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Название товара', 'Цена', 'Ссылка'])
    writer.writerows(parsed_data)

