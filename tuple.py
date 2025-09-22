# озгорбоочу

# 1>>> int 
# 1>>> float 3.33
# 3>>> complex 3j           
# 4>>> bool                true==1 false ==0
# 5>>> str string      
# 6>>> tuple кортеж 
# 7>>> frozenset



# озгоруучу типы данных 

# 1>>> list 
# 2>>> dict 
# 3>>> set множества
# # "" Кортежи (tuple)
# Упроядочнные неизменяемые последовательстви. 
# Пример: ""
# my_typle = (1, 'apple',3.14 )
#count(): Возвращает количество вхождений элемента в 
# № кортеже
# my_tuple = (1, 2, 4, 2, 4,)
# count_2  =my_tuple.count(2) #count_2 = 2
# index(): Возращает индекс первого вхождения элемента в кортеже.
# items = ('apple', 'banana', 'apple', 'orange')
# index_banana = items.index('banana')  index_banana = 1


age = int(input("Введите ваш возраст: "))
day = input("Введите день недели: ").lower()  
if age < 7:
    price = 0
elif 7 <= age <= 18:
    price = 100
elif 18 < age <= 60:
    price = 200
else:
    price = 50
if day in ["суббота", "воскресенье"] and price > 0:
    price = price // 2   
print(f"Цена билета: {price} сом")

