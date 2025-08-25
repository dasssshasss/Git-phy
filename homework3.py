# import pandas as pd

# # Загрузка данных
# orders = pd.read_csv('orders.csv', sep=',', encoding='utf-8')
# customers = pd.read_csv('customers.csv', sep=',', encoding='utf-8')
# contacts = pd.read_csv('contacts.csv', sep=',', encoding='utf-8')

# # Преобразование даты
# orders["order_date"] = pd.to_datetime(orders["order_date"], errors='coerce')

# # Список стран для фильтрации
# european_countries = ['Germany', 'France', 'Italy', 'Spain', 'UK', 'Russia']

# # Объединение таблиц
# merged_data = orders.merge(customers, on='customer_id', how='left') \
#                    .merge(contacts, on='customer_id', how='left')

# # Создание отдельных столбцов для года и квартала для удобства использования в query
# merged_data['year'] = merged_data['order_date'].dt.year
# merged_data['quarter'] = merged_data['order_date'].dt.quarter

# # Способ 1: Фильтрация с помощью квадратных скобок []
# filtered_data1 = merged_data[
#     (merged_data['country'].isin(european_countries)) &
#     (merged_data['year'] == 2023) &
#     (merged_data['quarter'].isin([1, 2]))
# ]

# # Удаление дубликатов и выбор полей
# result1 = filtered_data1[['order_id', 'total']].drop_duplicates(subset='order_id')
# total_sales1 = result1['total'].sum()

# # Способ 2: Фильтрация с помощью loc
# filtered_data2 = merged_data.loc[
#     (merged_data['country'].isin(european_countries)) &
#     (merged_data['year'] == 2023) &
#     (merged_data['quarter'].isin([1, 2]))
# ]

# # Удаление дубликатов и выбор полей
# result2 = filtered_data2[['order_id', 'total']].drop_duplicates(subset='order_id')
# total_sales2 = result2['total'].sum()

# # Способ 3: Фильтрация с помощью query
# filtered_data3 = merged_data.query(
#     "country in @european_countries and year == 2023 and quarter in [1, 2]"
# )

# # Удаление дубликатов и выбор полей
# result3 = filtered_data3[['order_id', 'total']].drop_duplicates(subset='order_id')
# total_sales3 = result3['total'].sum()

# # Вывод результатов (для проверки можно вывести любой из result1, result2, result3)
# print(result3)
# print(f"Сумма отобранных продаж: {total_sales3}")

# shop = pd.read_csv('shop.csv',sep=',', encoding='utf-8')

# #Преобразование дат
# shop["order_date"] = pd.to_datetime(shop["order_date"], errors='coerce')

# #Объединение таблиц


# filter_df = shop.query('order_date >= "2022-01-01" and order_date >= "2023-01-01"')

# gender = merged_df['gender'].value_counts(normalize=True) * 100
# print(gender.round(1))

