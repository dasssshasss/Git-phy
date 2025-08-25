

import pandas as pd 
products = pd.read_csv('products.csv',sep=',', encoding='utf-8')

customers = pd.read_csv('customers.csv',sep=',', encoding='utf-8')
df = pd.read_csv('orders.csv',sep=',', encoding='utf-8')
#print(products[4:10])
#loc выгрузка из указанных строк
#переиндексация строк 
#df_2 = products[4:10].reset_index(
#)
#print(df_2)

#Не указывается атрибут индеска
#df_2 = products[4:10].reset_index(drop=True)
#print(df_2)


#print(df_2.loc[5:7])

#iloc по индексации строк
#print(df_2)
#print(df_2.iloc[3:5])

#Сравнение loc iloc
#df_2 = products[4:10].reset_index(drop=True)
#print(df_2.loc[1:3])
#print(df_2.iloc[1:3])

#print(products.loc[[3,9,15]])
#print(products.iloc[[7]])

#print(products.loc[:,'category':'price'].head())
#print(products.iloc[:,1:4].head())

#print(products.loc[[10,20,30],'product_name'])
#print(products.iloc[[10,20,30],2])

#Маска для фильтрации с условиями
#mask = (products['category'] == 'Essential oil') & (products.loc[:,'price']>1000)
#print(products.loc[mask, 'category':'volume_ml'].head(3))

#Задание вывести заказы 2023 года, где сумма превышает 8000
#print(shop.info())
#order_date, total

#shop["order_date"] = pd.to_datetime(shop["order_date"], errors='coerce')
# mask = shop.loc[(shop['order_date']>='2023-01-01') & (shop['order_date']<='2023-12-31') & (shop['total'] > 8000)]

#mask = shop.loc[(shop['order_date'].dt.year==2023) & (shop['total'] > 8000)]
#print(mask['order_id'].count())

# Вывести строки с 5-й по 14-ю включительно (то есть индексы 5-14) с помощью iloc[] для customer_id
#print(customers.iloc[5:14]['customer_id'])

# Найти клиентов которые не зарегистрировались в 2023 году. Сьолбцы: customer_id, registration_date/.
#shop["registration_date"] = pd.to_datetime(shop["order_date"], errors='coerce')
#mask = shop.loc[shop['registration_date'].dt.year !=2023]
#print(mask[['customer_id','registration_date']].count())

#Вывести товары с volume_ml == 5.0 из строк с индексами от 20 до 30. Столбца: product_name, volume_ml/
#lines = products.iloc[20:31]
#mask = lines.loc[lines['volume_ml'] == 5.0]
#print(mask[['product_name','volume_ml']])

#метод query(фильтрация только по строкам)
df = pd.read_csv('shop.csv',sep=',', encoding='utf-8')
# filter_df= df.query('country == "Russia" and category == "Absolute"')[['order_id']]
# print(filter_df.head(1))

# filter_df_1 = df[(df['country']== 'Russia') & (df['category']== 'Absolute')][['order_id']]
# print(filter_df_1.head(1))

# #метод loc
# filter_df_2 = df.loc[(df['country']== 'Russia') & (df['category']== 'Absolute')][['order_id']]
# print(filter_df_2.head(1))
#Ссылаемся на условие query через @ 
# limit_price = 2000
# print(df.query('price>@limit_price')[['product_name','price']])

# categories = ['Perfume concentrate', 'Absolute']
# limit_price = 1000
# print(df.query('category in @categories and price >@limit_price')[['product_name']].drop_duplicates())

# print(df.query('5<= index <=8')[['product_name','price']])

#дубликатид 
# print(df[['product_name','price']].duplicated().sum())

# count_all = len(df[['product_name', 'price']])
# count_dublicates = df[['product_name','price']].duplicated(),sum()
# print(count_all)

#VALUE COUNTS - определение доли
#Определите спрос на бренды автомобилей . Рассчитайте долю покупок каждого бренда среди всех заказов,представленных в данных.
#Затем для данного бренда определите самую популярную модель
# cars = pd.read_csv('cars.csv',sep=',', encoding='utf-8')
# brand = cars['brand'].value_counts(normalize=True) * 100
# print(brand.round(1))
import pandas as pd

# Загрузка данных
orders = pd.read_csv('orders.csv', sep=',', encoding='utf-8')
customers = pd.read_csv('customers.csv', sep=',', encoding='utf-8')

# Преобразование дат
orders["order_date"] = pd.to_datetime(orders["order_date"], errors='coerce')

# Объединение таблиц
merged_df = pd.merge(orders, customers, on='customer_id')

# Правильная фильтрация: заказы с 2022-01-01 по 2023-12-31
filtered_df = merged_df[(merged_df['order_date'] >= '2022-01-01') & 
                        (merged_df['order_date'] <= '2023-12-31')]

# Подсчет количества заказов по полу без нормализации
gender_counts = filtered_df['gender'].value_counts()

print(gender_counts)