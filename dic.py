# #  Набор пар ключ значение 
# # пример
# a={
#     'name': 'nurel',
#     'age': '15',
#     'phone_number': '0509010309'
# }
# print(a)

# apple={ 
#     'brand': 'apple',
#     'model': 'iphon 17 pro max',
#     'color': 'orange titan',
#     'made in': 'USA',
#     "GB": '1TB',
#     'price': '2200$'
# }
# print(apple.items())

# data={'a':1, 'b':2, 'c':3}

# my_dict={
#     'name':'mika',
#     'age':25,
#     'city':'New York'
# }
# print(my_dict)

# my_dict={'name':'john','age':25,'city': 'New York'}
# all_keys=my_dict.keys()
# print(all_keys)

# data={'x':10,'y':20,'z':30}
# all_vallue=data.values()
# print(all_vallue)

# my_dict={'name':'Alice','age':30,'city':'paris'}
# all_items=my_dict.items()
# print(all_items)

# person={'name''bob''age':25}
# height=person.get('height',180)
# print(height)


# data = {'a': 1 ,'b': 2 ,'c': 3 }
# value_b = data.pop('b')




# d1 = {"имя": "Нурэл", "возраст": 14, "город": "Бишкек", "язык": "Python"}
# print("Исходный словарь:", d1)
# d1.pop("город", None) 
# print("После удаления ключа 'город':", d1)
# print()

# print("=== Задача 2: Добавление элемента ===")
# d2 = {"fruit": "apple", "count": 5}
# print("Исходный словарь:", d2)
# d2["price"] = 120
# print("После добавления пары 'price':", d2)
# print()

# print("=== Задача 3: Срез словаря (первые две пары) ===")
# d3 = {"a": 1, "b": 2, "c": 3, "d": 4}
# print("Исходный словарь:", d3)
# first_two = dict(list(d3.items())[:2])
# print("Первые две пары (как словарь):", first_two)
# print()

# print("=== Задача 4: Объединение словарей ===")
# left = {"x": 10, "y": 20}
# right = {"y": 99, "z": 30}
# print("Первый словарь:", left)
# print("Второй словарь:", right)
# merged = {**left, **right}
# print("Объединённый словарь (left + right):", merged)
# print()

# print("=== Задача 5: Замена значения ===")
# d5 = {"product": "bike", "color": "red", "stock": 12}
# print("Исходный словарь:", d5)
# d5["color"] = "black"
# print("После замены 'color' на 'black':", d5)
# print()





# lst = [10, 20, 30]
# lst.append(40)
# lst.append(50)
# lst.insert(2, 15)
# print(lst)


# lst = [1, 5, 3, 5, 7, 5]
# lst.remove(5)  
# print(lst)


# fruits = ['яблоко', 'банан', 'вишня', 'груша']
# index_cherry = fruits.index('вишня')
# print(index_cherry)


# numbers = [8, 3, 5, 2, 9, 1]
# numbers.sort()
# print(numbers)


# numbers = [2, 4, 6, 8, 10, 12, 14]
# even_index_elements = numbers[::2] 
# print(even_index_elements) 