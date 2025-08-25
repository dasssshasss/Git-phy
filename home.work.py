print("1.Lesson_1")
example_str = '***---Добро пожаловать!---***'
result1 = example_str.strip('*-')
print("1.Задание 1:", result1)

#Задание 2 
example_str = 'В строке, есть, ошибка, снова ошибка.'
result2 = example_str.replace(',','.').replace('ошибка','исправление')
print("2.Задание 2:", result2)

#Задание 3
example_str = 'Иванов;Петров;Сидоров;Кузнецов' 
surnames = example_str.split(';')
result3 = surnames[1]
print("3.Задание 3:", result3)

#Задание 4 
words = ['Скоро', 'будет', 'контрольная']
result4 = ' '.join(words) +'.'
print("4.Задание 4:",result4)

#Задание 5 
nums = [4, 2, 9, 0, 4, 7]
nums.remove(4)
nums.sort()
print("5.Задание 5:", nums)

#Задание 6
numbers = [10, 20, 30, 40] 
numbers.pop()
print("6.Задание 6:", numbers)

#Задание 7
numbers = [5, 2, 9, 1]
numbers.sort()
print("7.Задание 7:", numbers)

#Задание 8
nums = [3, 1, 3, 7, 3, 2] 
count = nums.count(3)
print("8.Задание 8:", count)

#Задание 9
color = ('RGB', 255, 0, 128)
mode, r, g, b = color
print("9.Задание 9:", mode, r, g, b)

#Задание 10
dictionary = {'a': 1, 'b': 2}
dictionary['c'] = 3
dictionary['a'] += 5
print("10.Задание 10:", dictionary)

#Задание 11
person = {'имя': 'Аня', 'город': 'Тверь'} 
print("11.Задание 11:" , person['имя']) 

#Задание 12
person = {'имя': 'Игорь'}
phone = person.get('Телефон', 'Неизвестно')
print("12.Задание 12:", phone)

#Лекция 2
print("2.Lesson_2")

#task1
import pandas as pd
print("1.Задание 1:")
df = pd.read_csv('orders.csv', sep=',', encoding='utf-8')
df['order_date'] = pd.to_datetime(df['order_date'])  # Преобразование даты
filter_df = df[(df['total'] >= 30000) & (df['total'] <= 40000)]
filter_df = filter_df[filter_df['order_date'] >= '2023-01-01']
print(filter_df[['order_id']])  

#task2
print("2.Задание 2:")
df_right = pd.read_csv('orders.csv', sep=',', encoding='utf-8')
df_right['order_date'] = pd.to_datetime(df_right['order_date'])  # Преобразование даты
df_left = pd.read_csv('customers.csv', sep=',', encoding='utf-8')
merged_df = pd.merge(df_right, df_left, on='customer_id')
filter_df = merged_df[(merged_df['customer_id'] >= 68) & (merged_df['customer_id'] <= 88)]
filter_df = filter_df[(filter_df['order_date'] >= '2022-01-01') & (filter_df['order_date'] <= '2022-12-31')]
print(filter_df[['order_id','total']].iloc[5:11])

#task3
print("3.Задание 3:")
df = pd.read_csv('products.csv', sep=',', encoding='utf-8')
filter_df = df[(df['price'] < 500) & (df['volume_ml'] == 5.0)]
print(filter_df[['product_name','price']])

#task4
print("4.Задание 4:")
df = pd.read_csv('customers.csv', sep=',', encoding='utf-8')
df['birth_date'] = pd.to_datetime(df['birth_date'])  # Преобразование даты
filter_df = df[(df['gender'] == 'F') & (df['birth_date'] <= '1994-12-31')]
print(filter_df[['customer_id','first_name','last_name','birth_date']])

#task5
print("5.Задание 5:")
df = pd.read_csv('orders.csv', sep=',', encoding='utf-8')
filter_df = df[(df['customer_id'] >= 10) & (df['customer_id'] <= 20)]
filter_df = filter_df[filter_df['total'] > 8000]
print(filter_df[['order_id','customer_id','total']])

#task6
print("6.Задание 6:")
df = pd.read_csv('orders.csv', sep=',', encoding='utf-8')
df['order_date'] = pd.to_datetime(df['order_date'])  # Преобразование даты
filter_df = df[(df['total'] >= 10000) & (df['total'] <= 15000)]
filter_df = filter_df[(filter_df['order_date'] >= '2023-01-01') & (filter_df['order_date'] <= '2023-12-31')]
print(filter_df[['order_id','total','order_date']])

#task7
print("7.Задание 7:")
df_right = pd.read_csv('orders.csv', sep=',', encoding='utf-8')
df_left = pd.read_csv('customers.csv', sep=',', encoding='utf-8')
df_left['birth_date'] = pd.to_datetime(df_left['birth_date'])  # Преобразование даты
merged_df = pd.merge(df_right, df_left, on='customer_id')
filter_df = merged_df[(merged_df['birth_date'] >= '1990-01-01') & (merged_df['birth_date'] <= '1990-12-31')]
print(filter_df[['order_id','customer_id']])

#task8
print("8.Задание 8:")
df = pd.read_csv('orders.csv', sep=',', encoding='utf-8')
df['order_date'] = pd.to_datetime(df['order_date'])  # Преобразование даты
filter_df = df[df['total'] > 5000]
filter_df = filter_df[(filter_df['order_date'] >= '2023-02-01') & (filter_df['order_date'] <= '2023-02-28')]
print(filter_df[['order_id','total','order_date']])

print("3.Lesson_3")
print("1.Задание 1:")
orders = pd.read_csv('orders.csv', sep=',', encoding='utf-8')
customers = pd.read_csv('customers.csv', sep=',', encoding='utf-8')
contacts = pd.read_csv('contacts.csv', sep=',', encoding='utf-8')

orders["order_date"] = pd.to_datetime(orders["order_date"], errors='coerce')

european_countries = ['Germany', 'France', 'Italy', 'Spain', 'UK', 'Russia']

# Объединение таблиц
merged_data = orders.merge(customers, on='customer_id', how='left') \
                   .merge(contacts, on='customer_id', how='left')

# Фильтрация с помощью query (один способ вместо трех)
filtered_data = merged_data.query(
    "country in @european_countries and order_date.dt.year == 2023 and order_date.dt.quarter in [1, 2]"
)

# Удаление дубликатов и выбор полей
result = filtered_data[['order_id', 'total']].drop_duplicates(subset='order_id')
total_sales = result['total'].sum()

# Вывод результатов
print(result)
print(f"Сумма продаж: {total_sales}")