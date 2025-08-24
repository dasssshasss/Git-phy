
#Задание 1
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
surnames = result3 = example_str.split(';')
result3 = surnames [1]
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
df = pd.read_csv('orders.csv',sep =',',encoding = 'utf-8')
filter_df = df[(((df['total']>=30000) & (df['total']<=40000)))]
filter_df = filter_df[filter_df['order_date']>='2023-01-01']
print( filter_df[['order_id']])  

#task2
print("2.Задание 2:")
df_right = pd.read_csv('orders.csv',sep=',', encoding='utf-8')
df_left = pd.read_csv('customers.csv',sep=',', encoding='utf-8')
merged_df = pd.merge(df_right, df_left, on='customer_id')
filter_df = merged_df[(merged_df['customer_id']>=68) & (merged_df['customer_id']<=88)]
filter_df = filter_df[(filter_df['order_date']>='2022-01-01') & (filter_df['order_date']<='2022-31-12')]
print(filter_df[['order_id','total']][5:11])


#task3
print("3.Задание 3:")
df = pd.read_csv('products.csv', sep =',', encoding='utf-8')
filter_df = df[(df['price']<500) & (df['volume_ml']==5.0)]
print(filter_df[['product_name','price']])

#task4
print("4.Задание 4:")
df = pd.read_csv('customers.csv',sep=',', encoding='utf-8')
filter_df = df[(df['gender']=='F') & (df['birth_date']<='1994-12-31')]
print(filter_df[['customer_id','first_name','last_name','birth_date']])

#task5
print("5.Задание 5:")
df = pd.read_csv('orders.csv',sep=',', encoding='utf-8')
filter_df = df[(df['customer_id']>=10) &  (df['customer_id']<=20)]
filter_df= filter_df[(filter_df['total']>8000)]
print(filter_df[['order_id','customer_id','total']])

#task6
print("6.Задание 6:")
df = pd.read_csv('orders.csv',sep=',', encoding='utf-8')
filter_df = df[(df['total']>=10000) & (df['total']<=15000)]
filter_df = filter_df[(filter_df['order_date']>='2023-01-01') & (filter_df['order_date']<='2023-12-31')]
print(filter_df[['order_id','total','order_date']])

#task7
print("7.Задание 7:")
df_right = pd.read_csv('orders.csv',sep=',', encoding='utf-8')
df_left = pd.read_csv('customers.csv',sep=',', encoding='utf-8')
merged_df = pd.merge(df_right, df_left, on='customer_id')
filter_df = merged_df[(merged_df['birth_date']>='1990-01-01') & (merged_df['birth_date']<='1990-12-31')]
print(filter_df[['order_id','customer_id']])

#task8
print("8.Задание 8:")
df = pd.read_csv('orders.csv',sep=',', encoding='utf-8')
filter_df = df[(df['total']>5000)]
filter_df = filter_df[(filter_df['order_date']>='2023-02-01') & (filter_df['order_date']<='2023-02-28')]
print(filter_df[['order_id','total','order_date']])

print("3.Lesson_3")
#TASK1
print("1.Задание 1:")
orders = pd.read_csv('orders.csv', sep=',', encoding='utf-8')
customers = pd.read_csv('customers.csv', sep=',', encoding='utf-8')
contacts = pd.read_csv('contacts.csv', sep=',', encoding='utf-8')

orders["order_date"] = pd.to_datetime(orders["order_date"], errors='coerce')

european_countries = ['Germany', 'France', 'Italy', 'Spain', 'UK', 'Russia']
# Объединение таблиц
merged_data = orders.merge(customers, on='customer_id', how='left') \
                   .merge(contacts, on='customer_id', how='left')

# Создание отдельных столбцов для года и квартала 
merged_data['year'] = merged_data['order_date'].dt.year
merged_data['quarter'] = merged_data['order_date'].dt.quarter

# Способ 1: Фильтрация с помощью []
filtered_data1 = merged_data[
    (merged_data['country'].isin(european_countries)) &
    (merged_data['year'] == 2023) &
    (merged_data['quarter'].isin([1, 2]))]

# Удаление дубликатов и выбор полей
result1 = filtered_data1[['order_id', 'total']].drop_duplicates(subset='order_id')
total_sales1 = result1['total'].sum()

# Способ 2: Фильтрация с помощью loc
filtered_data2 = merged_data.loc[
    (merged_data['country'].isin(european_countries)) &
    (merged_data['year'] == 2023) &
    (merged_data['quarter'].isin([1, 2]))]

# Удаление дубликатов и выбор полей
result2 = filtered_data2[['order_id', 'total']].drop_duplicates(subset='order_id')
total_sales2 = result2['total'].sum()

# Способ 3: Фильтрация с помощью query
filtered_data3 = merged_data.query(
    "country in @european_countries and year == 2023 and quarter in [1, 2]")

# Удаление дубликатов и выбор полей
result3 = filtered_data3[['order_id', 'total']].drop_duplicates(subset='order_id')
total_sales3 = result3['total'].sum()

print(result3)
print(f"Сумма продаж: {total_sales3}")
#TASK2
print("2.Задание 2:")
orders = pd.read_csv('orders.csv',sep=',', encoding='utf-8')
customers = pd.read_csv('customers.csv',sep=',', encoding='utf-8')

#Преобразование дат
orders["order_date"] = pd.to_datetime(orders["order_date"], errors='coerce')
customers["registration_date"] = pd.to_datetime(customers["registration_date"], errors='coerce')

#Объединение таблиц
merged_df = pd.merge(orders, customers, on='customer_id')

#Фильрация с помощью query
filter_df = merged_df.query('registration_date >= "2022-01-01" and order_date >= "2023-01-01" and total > 30000').drop_duplicates()
result = filter_df[['first_name', 'last_name', 'total']]
print(result)
num_records = len(result)
print(f"Количество продаж: {num_records}")

#TASK3
print("3.Задание 3:")
orders = pd.read_csv('orders.csv',sep=',', encoding='utf-8')
customers = pd.read_csv('customers.csv',sep=',', encoding='utf-8')
#Преобразование дат
orders["order_date"] = pd.to_datetime(orders["order_date"], errors='coerce')

#Объединение таблиц
merged_df = pd.merge(orders, customers, on='customer_id')

filter_df = merged_df.query('order_date >= "2022-01-01" and order_date <= "2023-12-31"')
gender_count = filter_df['gender'].value_counts() 
print(gender_count)

print("4.Lesson_4")
#TASK1 
print("1. Кол-во заказов по городам:")
df = pd.read_csv('group_orders.csv',sep=',', encoding='utf-8')
result = df.groupby('city')['order_id'].count().reset_index()
result.columns = ['city', 'order_count']
print(result)
#TASK2
print("2. Средняя сумма заказа по городам")
result = df.groupby('city')['total'].mean().reset_index()
result.columns = ['city', 'avg_order_total']
result['avg_order_total'] = result['avg_order_total']
print(result)
#TASK3
print("3. Самый популярный товар по количеству:")
product_quantity = df.groupby('product')['quantity'].sum()
# Находим товар с максимальным количеством продаж
most_popular_product = product_quantity.idxmax()
total_quantity = product_quantity.max()
print(f"product    {most_popular_product}")
print(f"total_quantity    {total_quantity}")
#TASK4
print("4. Общая выручка по месяцам:")
df["order_date"] = pd.to_datetime(df["order_date"], errors='coerce')
# Создание столбца с месяцем в формате "YYYY-MM"
df['order_month'] = df['order_date'].dt.to_period('M').astype(str)
# Группировка по месяцам и суммирование выручки
month_group = df.groupby('order_month')['total'].sum().reset_index()
month_group.columns = ['order_month', 'monthly_revenue']
print(month_group)
#TASK5
print("5. Топ - 3 города по средней сумме заказа:")
city_group = df.groupby('city')['total'].mean().reset_index()
city_group.columns = ['city','avg_order_total']
# Сортировка по убыванию средней стоимости и выбор топ-3
top_3_cities = city_group.sort_values('avg_order_total', ascending=False).head(3)
print(top_3_cities.to_string)

print("5.Lesson_5")
print("1.Задание 1:")
df_users=pd.read_csv('users_new.csv')
df_orders=pd.read_csv('orders_new.csv')
merged_df = df_orders.merge(df_users, on='user_id', how='left')
north_users = merged_df.query('region == "North" and age < 30')
result = north_users.groupby(['user_id', 'name']).size().reset_index(name='order_count')
print(result[['name', 'order_count']])

#TASK2
print("2.Задание 2:")

#Создание столбца total
df_orders['total'] = df_orders['price'] * df_orders['quantity']
filter_df_orders = df_orders.query('product == "C" and price * quantity > 250') 
print(filter_df_orders)

#TASK3
print("3.Задание 3:")
df_orders=pd.read_csv('orders_new.csv')
# Подсчет количества заказов для каждого продукта
product_counts = df_orders['product'].value_counts().reset_index()
product_counts.columns = ['product', 'order_count']
print(product_counts)
#TASK4
print("4.Задание 4:")
df_users=pd.read_csv('users_new.csv')
df_orders=pd.read_csv('orders_new.csv')
#Соединение таблиц
merged_df = df_orders.merge(df_users, on='user_id', how='left')
# Вычисление общей суммы заказов (цена × количество)
merged_df['total'] = merged_df['price'] * merged_df['quantity']
#Создание сводной таблицы 
data_pivot = merged_df.pivot_table(index = ['region'],
                           columns = 'product', values = 'total', aggfunc = 'sum')
print(data_pivot)

#TASK5
print("5.Задание 5:")
merged_df = df_orders.merge(df_users, on='user_id', how='left')
# Подсчет количества заказов для каждого пользователя
user_order_count = merged_df.groupby(['user_id', 'name']).size().reset_index(name='order_count')
# Фильтрация пользователей с более чем 1 заказом
frequent_users = user_order_count[user_order_count['order_count'] > 1]
print(frequent_users[['name', 'order_count']].reset_index(drop=True))