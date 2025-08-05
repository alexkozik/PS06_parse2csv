## Part1.1 Get data
# import requests
# from bs4 import BeautifulSoup
# url = "https://"
# response = requests.get(url)
# soup = BeautifulSoup(response.text, "html.parser")
# rows = soup.find_all("tr")
# # tr - каждый ряд таблицы
# # td - каждая ячейка внутри ряда таблицы
# data = []
#
# for row in rows:
#     cols = row.find_all("td")
#     # Используем укороченный вариант цикла for
#     # Для удаления пробелов и других лишних символов используем функцию strip
#     cleaned_cols = [col.text.strip() for col in cols]
#     # Чтобы удалить пробелы, оставляем ()
#     # Чтобы удалить какие-то символы из начала и конца, пишем ('то-что-надо-удалить')
#     data.append(cleaned_cols)
#     # Функция append добавляет в список.
# print(data)

## Part1.2 Convert data
#
# data = [
#     ['100', '200', '300'],
#     ['400', '500', '600']
#     ]
# # С сайта мы получаем именно списки.
# numbers = []
#
# # Вариант 1
# for row in data:
#     numbers_row = []
#     for text in row:
#         number = int(text)
#         numbers_row.append(number)
#     numbers.append(numbers_row)
# print(numbers)
#
# # Вариант 2
#
# numbers = [[int(text) for text in row] for row in data]
# print(numbers)

## Part1.3 Filter data

data = [
    [100, 110, 120],
    [400, 500, 600],
    [150, 130, 140]
    ]
filtred_list = []
for row in data:
    for item in row:
        if item <= 400:
            filtred_list.append(item)
print(filtred_list)
