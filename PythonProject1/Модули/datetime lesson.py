# Класс date
# Для работы с датами воспользуемся классом date,
# который определен в модуле datetime. Для создания
# объекта date мы можем использовать конструктор date,
# который последовательно принимает три параметра: год, месяц и день.

from datetime import datetime, timedelta, date
#
# # yesterday = datetime.date(2017, 5, 2)
# # print(yesterday)  # 2017-05-02
#
# now = datetime.now()
# future = now + timedelta(days=10)
# print(now)
# print(future.date())
# print(now.time())
# print(now.day)
# print(now.year)
# print(now.month)
#
#
# birthday = date(2002, 6, 22)
# age = (date.today() - birthday).days // 365
# print(f'age: {age}')

# today = date.today()
# print(today)
# print(f'{today.day}.{today.month}.{today.year}')
#
# now = datetime.now()
#
# formatted = now.strftime("%d.%m.%Y %H:%M:%S") # Преобразует дату в строку
# print("Форматированная дата:", formatted)
# #
# parsed = datetime.strptime("21.10.2025", "%d.%m.%Y") # Преобразует строку в дату
# print("Обратно в дату:", parsed)

# задание 1
# now = datetime.now()
# today = date.today()
# week_day = today.weekday()
#
#
# if week_day == 0:
#     day ='пн'
# elif week_day == 1:
#     day ='вт'
# elif week_day == 2:
#     day ='ср'
# elif week_day == 3:
#     day ='чт'
# elif week_day == 4:
#     day ='пт'
# elif week_day == 5:
#     day ='сб'
# else:
#     day ='вс'
#
# print(f'{now.strftime('%H:%M:%S')}, {today}, {day}')
# задание 3
# birthday = input("Введите дату рождения (месяц, день, год): ")
#
# age = (date.today() - birthday).days // 365
#
# print(f'Вам {age} лет')









# 🏨 Практическое задание: «Система бронирования отелей»
# 🎯 Цель задания
#
# Научиться создавать и использовать классы и объекты в Python, работать с датами через модуль datetime, а также применять методы класса для организации данных и выполнения аналитики.
#
# 📋 Задача
#
# Ваша задача — разработать программу для управления бронированиями номеров в отеле.
#
# Программа должна позволять пользователю:
#
# Создавать новое бронирование:
#
# Вводить имя клиента, номер комнаты, даты заезда и выезда, цену за ночь.
#
# Просматривать все текущие бронирования.
#
# Отменять бронирование по имени клиента.
#
# Считать, сколько дней будет длиться проживание клиента.
#
# Проводить аналитику по бронированиям:
#
# общее количество бронирований,
#
# общую стоимость всех бронирований,
#
# среднюю стоимость одного бронирования,
#
# среднее количество дней проживания.
#
# 🏷 Ключевые требования
#
# Использовать классы и объекты:
#
# Класс Booking для одного бронирования с атрибутами:
#
# имя_клиента, номер_комнаты, дата_заезда, дата_выезда, цена_за_ночь.
#
# Методы класса Booking:
#
# количество_дней() — вычисляет количество дней между датой заезда и выезда.
#
# стоимость() — вычисляет стоимость проживания (количество_дней * цена_за_ночь).
#
# Класс Hotel для управления списком бронирований:
#
# Атрибут: список всех бронирований.
#
# Методы:
#
# добавить_бронирование()
#
# показать_бронирования()
#
# отменить_бронирование()
#
# анализ() — вывод аналитики по всем бронированиям.
#
# Работа с модулем datetime для корректного подсчета дней проживания.
#
# Реализация меню в консоли для взаимодействия с пользователем:
#
# Добавить бронирование
#
# Показать бронирования
#
# Отменить бронирование
#
# Анализ
#
# Выход



from datetime import datetime

class Booking:
    def __init__(self, name, num_room, check_in, check_out, price):
        self.name = name
        self.num_room = num_room
        self.check_in = datetime.strptime(check_in, "%Y-%m-%d")
        self.check_out = datetime.strptime(check_out, "%Y-%m-%d")
        self.price = int(price)

    def num_days(self):
        return (self.check_out - self.check_in).days

    def all_price(self):
        print(self.num_days() * self.price)
        return self.num_days()

class Hotel:
    def __init__(self):
        self.clients_list=[]

    def add(self):
        name = input('Введите имя клиента: ')
        num = input('Введите номер комнаты: ')
        go_in = input('Введите дату заезда (год-месяц-день): ')
        go_out = input('Введите дату выезда (год-месяц-день): ')
        prise_day = int(input('Введите цену за ночь: '))
        clients_list = [name, num, go_in, go_out, prise_day]
        self.clients_list.append(clients_list)
        print(self.clients_list)
        print(f'Бронирование успешно добавлено')

    def watch_clients(self):
        print(self.clients_list)

    def remove(self):
        remove_name = input('Введите имя клиента: ')
        for i in self.clients_list:
            if remove_name == i[0]:
                self.clients_list.remove(i)

    def analiz(self):
        global average_prise, all_prise, all_clients
        try:
            all_prise = 0
            for price in self.clients_list:
                all_prise += price[4]
            all_clients = len(self.clients_list)
            average_prise = all_prise / all_clients
        except ZeroDivisionError:
            print('клиентов пока что нет')

        print('Аналитика по бронированиям:')
        print(f'— Общее количество бронирований: {all_clients}')
        print(f'— Общая стоимость всех бронирований: {all_prise}')
        print(f'— Средняя стоимость одного бронирования: {average_prise}')

    def menu(self):
        hotel = Hotel()
        while True:
            print("1. Добавить бронирование")
            print("2. Показать бронирования")
            print("3. Отменить бронирование")
            print("4. Анализ бронирований")
            print("5. Выход")
            choice = input("Выберите действие (1–5): ")

            if choice == '1':
                hotel.add()
            elif choice == '2':
                hotel.watch_clients()
            elif choice == '3':
                hotel.remove()
            elif choice == '4':
                hotel.analiz()
            elif choice == '5':
                return '👋'
            else:
                print('попробуйте снова.\n')
a1 = Hotel()
a2 = Booking('Aslan', 5, '2025-10-24', '2025-10-28', 800)
print(a2.all_price())
print(a1.menu())