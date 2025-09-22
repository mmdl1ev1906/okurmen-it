# # # """""" Списки (list)



# # # Упрадядочные изменямые последоватнльности. примеры:"""""""


# # # append()  Дщбавляет элемент в конец списка.


# # my_list = [1, 2, 3]
# # list.append(4)  #my_list = [1, 2, 3, 4]


# # #insert();  вставлят элемент по указанному индексу. 



# # numbers = [1, 2, 3]
# # numbers.insert (1, 10 )   #numbers = [1, 10, 2, 3]


# # # #revemore() Удаляет первое вхождения элемента из списка 

# # # numbers = [1, 2, 3, 2, 4]
# # # numbers.revome(2)   #   numbers = [1, 2, 3, 4]


# # # #index(): Сортирует элементы списка. 

# # # fruits = ['яблоко' 'груша' 'апельсин']
# # # index_pear = fruits.index('груша')  # index_pear = 1 

# # # #sort(): Сортирует элементы списка.

# # # numbers = [1, 2, 3, 4, 6, 8, 4,]
# # # numbers.sort() # numbers = [1, 2, 3, 4, 5]



# # # my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# # # sublist = my_list[ 1: 5 ]
# # # print(sublist)


# # # numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# # # sliced_numbers = numbers[1:9:9]
# # # print(sliced_numbers)


# # # БД  
# # login = 'mamadaliev'
# # password = 1234567





# # #проверка 
# # user 


# while True:
#  hour  = int(input("Введите текущий час:( от 0 до 24): "))
            
#  if 5 <= hour < 12:
#   print(" доброе утро! ")
#  elif 12 <= hour < 18:
#   print(" доброе день ! ")
#  if 18 <= hour < 24 or 0 <= hour < 5:
#   print(" доброе вечер! ")
#  else: 
#    print("некорруктный ввод времени ")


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



# # name = input ('Ведите никнейм: ')
# # print  = ("Добро пожалавать в игру выбрите  один из этих дверей (один черный другой красный ) ")
# # print("1--> черный ")
# # print("2--> красный ")
# # user = input ("1 or 2?")
# # if user == "1":
# #     print("ты открыл черный двер....")
# #     print(" выбирай один из  этих придметов....")
# #     print(" 1--> дубинка")
# #     print(" 2--> нож")
# #     user2 = input("1 and 2:")
# #     if  user2 == '1':
# #         print(" игрок умер ")
# #     elif user2 == '2':
# #         print = (" у тебя в руках нож  и у тебя cпереди такой большой человек он хочет тебя убить что ты сделал(а)бы убегалбы или  осталсябы с ним  дратся выбирай один  из них? ")
# #         print("1--> убегалбы ")
# #         print("2--> осталсбы с ним дратьса")
# #         user2 = input("1 and 2:")
# #         if  user2 == '1':
# #             print("игрок умер")
# #         elif user2 == "2" :
# #             print(" вы выйграли игра окончена ")
            
# # elif user == '2'
# print = ("ты открыл красный двер")
# print = (" выбирай один из этих прдметов ")
# print = ("1-->  дубинка ")
# print = ("2-->  ")




# print  = ("Добро пожалавать в игру  ")
# print  = (" Игра называеться  Мафия ")
# print  = (" Здесь есть 10 карты выбирите один из этих карты ")
# print("1--> мирный житель ")
# print("2--> мирный житель ")
# print("3--> доктор ")
# print("4--> мирный житель ")
# print("5--> мент ")
# print("6--> мирный житель ")
# print("7--> мафия  ")
# print("8--> мырный житель ")
# print("9--> мент")
# print("10--> доктор ")
# user = input ("")
# print  = ("Добро пожалавать в игру  ")
# print  = (" Игра называеться  Мафия ")
# print  = (" Здесь есть 10 карты выбирите один из этих карты ")
# print("1--> ")
# print("2--> ")
# print("3--> ")
# print("4--> ")
# print("5--> ")
# print("6--> ")
# print("7--> ")
# print("8--> ")
# print("9--> ")
# print("10--> ")
# user = input =




# import random
# import time

# def input_int(prompt, min_v, max_v):
#     while True:
#         try:
#             v = int(input(prompt))
#             if v < min_v or v > max_v:
#                 print(f"Введите число от {min_v} до {max_v}.")
#                 continue
#             return v
#         except:
#             print("Неправильный ввод. Введите число.")

# def print_players(players, reveal_dead=False):
#     print("\nИгроки:")
#     for i, p in enumerate(players):
#         status = " (мертв)" if p['alive']==False else ""
#         role = p['role'] if reveal_dead else ""
#         print(f" {i}. {p['name']}{status} {role}")
#     print()

# def assign_roles(names):
#     n = len(names)
#     roles = []
#     # Простейшее распределение ролей в зависимости от числа игроков
#     if n < 4:
#         print("Слишком мало игроков. Нужны минимум 4.")
#         return None
#     elif 4 <= n <= 6:
#         roles = ['mafia', 'detective', 'doctor'] + ['town']*(n-3)
#     elif 7 <= n <= 9:
#         roles = ['mafia','mafia', 'detective', 'doctor'] + ['town']*(n-4)
#     else:
#         roles = ['mafia','mafia','mafia', 'detective', 'doctor'] + ['town']*(n-5)

#     random.shuffle(roles)
#     players = []
#     for i, name in enumerate(names):
#         players.append({'name': name, 'role': roles[i], 'alive': True})
#     return players

# def check_win(players):
#     mafia_count = 0
#     town_count = 0
#     for p in players:
#         if p['alive']:
#             if p['role'] == 'mafia':
#                 mafia_count += 1
#             else:
#                 town_count += 1
#     # Победа мафии если мафия >= мирных
#     if mafia_count >= town_count and mafia_count > 0:
#         return 'mafia'
#     # Победа мирных если мафии нет
#     if mafia_count == 0:
#         return 'town'
#     return None

# def alive_indices(players):
#     return [i for i,p in enumerate(players) if p['alive']]

# def night_phase(players):
#     print("\n--- НОЧЬ ---")
#     time.sleep(0.5)
#     alive = alive_indices(players)
#     # Мафия выбирает жертву (модератор вводит индекс)
#     mafia_players = [i for i,p in enumerate(players) if p['alive'] and p['role']=='mafia']
#     if len(mafia_players) == 0:
#         mafia_target = None
#     else:
#         print_players(players)
#         mafia_target = input_int("Мафия: введите индекс игрока для убийства: ", 0, len(players)-1)
#         if players[mafia_target]['alive'] == False:
#             print("Игрок уже мёртв. Ход мафии пропущен.")
#             mafia_target = None

#     # Доктор выбирает, кого лечить
#     doctor_players = [i for i,p in enumerate(players) if p['alive'] and p['role']=='doctor']
#     if len(doctor_players) == 0:
#         save_target = None
#     else:
#         print_players(players)
#         save_target = input_int("Доктор: введите индекс игрока для лечения (или тот же, или другой): ", 0, len(players)-1)
#         if players[save_target]['alive'] == False:
#             print("Игрок уже мёртв. Лечение не действует.")
#             save_target = None

#     # Детектив расследует
#     detective_players = [i for i,p in enumerate(players) if p['alive'] and p['role']=='detective']
#     detective_result = None
#     if len(detective_players) == 0:
#         pass
#     else:
#         print_players(players)
#         suspect = input_int("Детектив: введите индекс игрока для расследования: ", 0, len(players)-1)
#         if players[suspect]['alive']:
#             # выдаём роль детективу через модератора (секретно)
#             if players[suspect]['role'] == 'mafia':
#                 detective_result = (suspect, True)
#             else:
#                 detective_result = (suspect, False)
#         else:
#             print("Выбран мёртвый игрок, расследование пустое.")

#     # Разрешаем последствия ночи
#     killed = None
#     if mafia_target is None:
#         killed = None
#     else:
#         if save_target is not None and mafia_target == save_target:
#             killed = None  # спасли
#         else:
#             # Если цель жива — убиваем
#             if players[mafia_target]['alive']:
#                 players[mafia_target]['alive'] = False
#                 killed = mafia_target

#     return killed, detective_result

# def day_phase(players, killed, detective_result):
#     print("\n--- ДЕНЬ ---")
#     if killed is None:
#         print("Никто не был убит этой ночью.")
#     else:
#         print(f"Игрок {killed} ({players[killed]['name']}) был найден мёртв.")
#     if detective_result is not None:
#         idx, is_mafia = detective_result
#         print(f"Детектив расследовал игрока {idx} ({players[idx]['name']}). Результат: {'мафия' if is_mafia else 'не мафия'} (скажите детективу секретно).")
#     print_players(players)
#     # Голосование на дневной казни
#     alive = alive_indices(players)
#     if len(alive) <= 1:
#         print("Мало игроков для голосования.")
#         return None
#     vote_counts = {i:0 for i in alive}
#     print("Голосование: каждый живой игрок (модератор) вводит индекс для линча.")
#     for voter in alive:
#         prompt = f"Игрок {voter} ({players[voter]['name']}) голосует за (индекс): "
#         choice = input_int(prompt, 0, len(players)-1)
#         if players[choice]['alive']:
#             if choice in vote_counts:
#                 vote_counts[choice] += 1
#         else:
#             print("Голос за мёртвого — не учитывается.")
#     # Найти максимум голосов
#     max_votes = -1
#     max_idx = None
#     tie = False
#     for i,v in vote_counts.items():
#         if v > max_votes:
#             max_votes = v
#             max_idx = i
#             tie = False
#         elif v == max_votes:
#             tie = True
#     if max_votes == 0:
#         print("Никто не получил голосов. Никого не вешают.")
#         return None
#     if tie:
#         print("Ничья голосов — никто не вешается.")
#         return None
#     # Повесить максимального
#     players[max_idx]['alive'] = False
#     print(f"Игрок {max_idx} ({players[max_idx]['name']}) повешен (роля: {players[max_idx]['role']}).")
#     return max_idx

# def main():
#     print("=== Игра Мафия (консоль) ===")
#     n = input_int("Сколько игроков? (4-15): ", 4, 15)
#     names = []
#     for i in range(n):
#         nm = input(f"Имя игрока {i}: ").strip()
#         if nm == "":
#             nm = f"Player{i}"
#         names.append(nm)
#     players = assign_roles(names)
#     if players is None:
#         return
#     print("\nРоли распределены. Модератор сообщает роли игрокам по очереди.\n")
#     # Показываем роли для модератора/каждого по очереди
#     for i,p in enumerate(players):
#         print(f"{i}. {p['name']} — роль: {p['role']}")
#         time.sleep(0.4)
#     print("\nНачинаем игру.\n")
#     round_num = 1
#     while True:
#         print(f"\n=== Раунд {round_num} ===")
#         killed, detective_result = night_phase(players)
#         # Проверка на победу после ночи (включая убийство)
#         win = check_win(players)
#         if win is not None:
#             break
#         lynched = day_phase(players, killed, detective_result)
#         # Проверка на победу после дня
#         win = check_win(players)
#         if win is not None:
#             break
#         round_num += 1
#     print("\n=== ИГРА ОКОНЧЕНА ===")
#     if win == 'mafia':
#         print("Победила МАФИЯ!")
#     else:
#         print("Победили МИРНЫЕ!")
#     print("Итоговые роли:")
#     print_players(players, reveal_dead=True)


# Короткие пояснения и советы:

# Код простой — все ветвления написаны через if / elif / else.

# Это консольный «бэкенд» — модератор вручную вводит действия мафии/доктора/детектива, что позволяет сохранять секретность (игро# ки закрывают глаза / уходят от экрана). Можно адаптировать под телеграм-бота или веб-сервер, если нужно — тогда добавлю пример (без class, тоже с if/elif).






