#Создание сводных таблиц
import pandas as pd

df = pd.read_csv('data_final.csv')
# # print(df.head())

# data_pivot = df.pivot_table(index = ['category_name','subcategory_name'],
#                             columns='source', values = 'visits', aggfunc= 'sum')
# # print(data_pivot)

# data_pivot_with_reset = data_pivot.reset_index()
# # print(data_pivot_with_reset.head(10))



# data_group = df.groupby(['category_name','subcategory_name','source']).agg({'visits':'sum'})
# print(data_group.head(10))

# data_group['daily_visits'] = data_group['visits']/30
# print(data_group.head(10))

#Создайте в таблице data_pivot столлбец 'ratio' и сохраните в нем значения отношения органик к директ. выведите первые 10 значений строк 
# df = pd.read_csv('data_final.csv')
# data_pivot = df.pivot_table(index = ['category_name','subcategory_name'],
#                             columns='source', values = 'visits', aggfunc= 'sum')
# data_pivot['ratio'] = data_pivot['organic'] /data_pivot['direct']
# # print(data_pivot.head(10)) #первые 10
# #ascending= False сортировка по убыванию, ascending=true по возрастанию
# # print(data_pivot.sort_values('ratio',ascending=False).tail(10)) 
# #Отсортировать по столбцу ратио в порядке убывания и выведите последние 10 сток где прямой трафик больше 1000

# print(data_pivot[data_pivot['direct']>1000].sort_values('ratio',ascending=False).tail(10)) 
# #Задание 1
# Создайте сводную таблицу, где:
# •  строки — category_name и s'ubcategory_name',
# •  столбцы — source,
# •  значения — сумма визитов (visits).
df = pd.read_csv('shop_visits.csv')
# print(df.head())
# data_pivot = df.pivot_table(index = ['category_name','subcategory_name'],
#                             columns = 'source', values = 'visits', aggfunc ='sum')
# print(data_pivot)
# # Выведите последние 5 записей, где трафик из источника direct превышает 5000, отсортированные по ratio.
# #Создаем ratio столбец
# data_pivot['ratio'] = data_pivot['organic'] / data_pivot['direct'] 
# print(data_pivot[data_pivot['direct']>5000].sort_values('ratio'))

#Метод ренейм
df = pd.read_csv('shop.csv')

# new_perem = df.rename(columns={'phone':'Телефон', 'address': 'Адрес'}, inplace = False)

# print(new_perem.info())3