# def main(): 
#     a = 5
#     b = 10
#     c = a + b
#     print(c)

# main()
# f = 10
# h = 39
# g = f + h 
# print(g)


# def func():
#     print('usman dembele')
#     print(45 + 45)
# func()
# print('hello')

# main()

# import random

# def game():

#     print("Добро пожаловать в игру 'Угадай число'!")
#     print("Я загадал число от 1 до 100. Попробуй угадать!")

#     secret_number = random.randint(1, 101)
#     attempts = 0
#     guesses = []

#     while True:
#         try:
#             guess = int(input("Введи число: "))
#             attempts += 1
#             guesses.append(guess)

#             if guess < secret_number:
#                 print("Моё число больше!")
#             elif guess > secret_number:
#                 print("Моё число меньше!")
#             else:
#                 print(f"Поздравляю! Ты угадал число {secret_number} за {attempts} попыток 🎉")
#                 print("Твои попытки:", guesses)
#                 break
#         except ValueError:
#             print("Пожалуйста, введи целое число!")
# game()

# import random
# def game():
#     import time
#     print("Привет  это игра называется барабан")
#     secret_number = random.randint(100, 1000)
#     if user ==
# аргумент 
# def main(a, b, c):
#     print (a + b - c)
# main(53, 22, 55)

def calc_discount(price, discount):
    if discount > 100:
        print("Скидка слишком большая!")
        return price
    else:
        discounted_price = price * (1 - discount / 100)
        return discounted_price
try:
    price = float(input("Введите цену товара: "))
    discount = float(input("Введите процент скидки: "))

    if price < 0 or discount < 0:
        print("Цена и скидка не могут быть отрицательными.")
    else:
        final_price = calc_discount(price, discount)
        print(f"Цена с учетом скидки: {round(final_price, 2)} руб.")
except ValueError:
    print("Ошибка: введите числовые значения.")
