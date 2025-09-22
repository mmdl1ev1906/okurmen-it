# myvar = {"name" : "нурэл", "age" : 19}
# txt = "меня зовут {name}  мне {age} лет!"
# print(txt.format_map(myvar))    

# print('Hello world')
# while True:
#     print("Простой калькулятор")
#     print("Доступные операции")
#     print("1. Сложение")
#     print("2. Вычитание")
#     print("3. Умножение")   
#     print("4. Деление")
#     print("5. Выход")
#     operation = input ("Выберите операцию (1/2/3/4/5):")
#     if operation == '5':
#         print("Выход из калькуляторо.")
#         break
#     if operation in ('1', '2', '3', '4'):
#         num1 = float(input("Введите первое число: "))
#         num2 = float(input("Введите второе число: "))

#         if operation == '1':
#             print("Результат:", num1 + num2)
#         elif operation == '2':
#             print("Результат:", num1 - num2)
#         elif operation == '3':
#             print("Результат:", num1 * num2)
#         elif operation == '4':
#             if num2 != 0:
#                 print("Результат:", num1 / num2)
#             else:
#                 print("Ошибка: деление на н")
#     else:
#         print("Неверный ввод, попробуйте снова.")

# while True:
#  hour  = int(input("Введите текущий час:( от 0 до 24): "))
            
#  if 5 <= hour < 12:
#   print(" доброе утро! ")
#  elif 12 <= hour < 18:
#   print(" доброе день ! ")
#  if 18 <= hour < 24 or 0 <= hour < 5:
#   print(" доброе вечер! ")
#  else: 
#    print("некорруктный ввод")
# import random
# import time
# print("Привет это  игра камин ножница")
# time.sleep(3)
# Coin = random.randint(1,2)
# if Coin == 1:
#     time.sleep(2)
#     print("выпало камин")
# elif Coin == 2:
#     time.sleep(2)
#     print("выпало ножница")

# while True:
#  num = int(input("Введите число: "))
#  print(f"Таблица умножения для {num}:")
#  for i in range(1, 11):
#    print(f"{num} x {i} = {num * i}")


# coins = 100
# spent = 0

# print("У тебя есть 100 монет.")
# print("Доступные товары:")
# print("яблоко - 20 монет")
# print("хлеб - 30 монет")
# print("молоко - 40 монет")
# print("стоп - завершить покупки")

# while True:
#     choice = input("Что хочешь купить? ")

#     if choice == "стоп":
#         break

#     if choice == "яблоко":
#         price = 20
#     elif choice == "хлеб":
#         price = 30
#     elif choice == "молоко":
#         price = 40
#     else:
#         print("Такого товара нет!")
#         continue

#     if coins >= price:
#         coins -= price
#         spent += price
#         print(f"Ты купил {choice}. Осталось монет: {coins}")
#     else:
#         print("Недостаточно средств!")

# print(f"Ты потратил {spent}, осталось {coins}")


# correct_pin = "2010"  
# balance = 1000      

# pin = input("Введите PIN: ")

# if pin == "":
#     print("PIN не может быть пустым!")
# elif pin != correct_pin:
#     print("Неверный PIN! Доступ запрещён.")
# else:
#     print("Добро пожаловать в банкомат!")
#     while True:
#         print("\nВыберите действие:")
#         print("1 - Проверить баланс")
#         print("2 - Снять деньги")
#         print("3 - Пополнить счёт")
#         print("4 - Выйти")
        
#         choice = input("Ваш выбор: ")

#         if choice == "1":
#             print(f"Ваш баланс: {balance}")
#         elif choice == "2":
#             amount = int(input("Сколько снять? "))
#             if amount > balance:
#                 print("Недостаточно средств!")
#             else:
#                 balance -= amount
#                 print(f"Успешно снято! Остаток: {balance}")
#         elif choice == "3":
#             amount = int(input("Сколько пополнить? "))
#             balance += amount
#             print(f"Счёт пополнен! Новый баланс: {balance}")
#         elif choice == "4":
#             print("Спасибо, что воспользовались банкоматом!")
#             break
#         else:
#             print("Неверный выбор. Попробуйте снова.")

print(is_prime(7))  
print(is_prime(10))