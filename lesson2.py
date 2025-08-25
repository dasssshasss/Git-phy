import pandas as pd
#data = pd.DataFrame()

#data['страны'] = ['Россия', 'Турция', 'Китай','Беларусь']
#data['столицы'] =  ['Москва','Стамбул','Пекин','Минск']

#print(data)
#способ 2 
#data_countries = [['Россия', 'Москва'],['Турция','Анкара'],
                # ['Китай','Пекин'], ['Беларусь','Минск']]

#data_2 = pd.DataFrame(data_countries, columns = ['Страны','Столицы'])
#print(data_2)


#способ 3 
#data_3 = pd.DataFrame({
  #'Страны': ['Россия','Турция','Китай','Беларусь'],
  #'Столицы': ['Москва','Анкара','Пекин','Минск']
#})
#print(data_3)



#orders = pd.read_csv('orders.csv', sep=',',encoding='utf-8')
#print(orders.head(2))
#вывод всех строк наполнение файла
#print(orders.to_string())

#вывод последних 5 строк
#print(orders.tail())


#вывод случайной строки
#print(orders.sample())

#наполнение файла
#print(orders.shape)

#print(len(orders))

#инфа о датафрейм
#orders.info(memory_usage='deep')

#Создать свой датафрейм из 3 столбцов и 5 значений

#data_1 = pd.DataFrame({
    #'Name' : ['Nastya','Sveta','Lena','Dsaha','Masha'],
    #'Surname' : ['Sif','Grish','Ser','Smi','Eg'],
    #'City' : ['Korolev','Korolev','Korolev','Korolev','Korolev']
#             })
#print(data_1)

#вывод первых 10 строк
#data = pd.read_csv('customers.csv', sep=',', encoding='utf-8')
#print(data.head(10))

#Объединение таблиц
#orders = pd.read_csv('orders.csv',sep=',',encoding='utf-8')
#customers = pd.read_csv('customers.csv',sep=',',encoding='utf-8')

#shop = customers.merge(orders, on = 'customer_id', how='inner')
#print(shop)

#df_left = pd.DataFrame({
    #'id':[1,2,3],
   # 'name': ['Ann','Ivan', 'Dary']
#})
#df_right = pd.DataFrame({
#'user_id':[2,4,3],
#'order_total':[1000,5000,7000]
#})

#merged = df_left.merge(df_right, left_on='id',right_on='user_id', how='inner')
#print(merged)


#orders = pd.read_csv('orders.csv',sep=',',encoding='utf-8')
df = pd.read_csv('products.csv',sep=',',encoding='utf-8')
#print(df.head())
#Отсекает указанные столбцы
#print(df.drop(columns=['product_id','volume_ml']).head())

#Фильтрация по строкам по индексам
#print(df[50:51])

#Фильтрация по строкам и столбцам
#print(df[9:19][['product_id','price']])

#Фильтрация методом маски тру фолс с условием

#print(df[df['price']>2000])

#Условие категория абсолют и цена и порядок знаков прямой слэш = или
#print(df[(((df['price']>=500) & (df['price']<=1000)) | (df['price']>2000)) &
   #    (df['category']=='Absolute')]['product_name'])


#Условия с фильтрацией то же самое другим способом
filter_df = df[(((df['price']>=500) & (df['price']<=1000)) | (df['price']>2000))]
filter_df = filter_df[filter_df['category']=='Absolute']
print(filter_df[['product_name']])           