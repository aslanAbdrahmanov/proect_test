# class Car:
#     # поля
#     model = 'BMW'
#     age = 2024
#     color = 'black'
#     country = 'Germany'
#
#     # методы
#     def start(self):
#         return f'вкл мотор'
#
#     def move(self):
#         return 'начать движение'
#
#     def stop(self):
#         return 'выкл мотор'
#
# car = Car()
# print(car.start())
# print(car.move())
# print(car.stop())
from random import choice

from PythonProject1.декораторы.практика import retry


# class School:
#     name = 'Aslan'
#     age = 16
#     clas = '10e'
#     lessons = ['алгебра', 'русский язык', 'физика', 'иностранный язык']
#
#     def info(self):
#         return f'Информация о студенте: \nимя студента: {School.name} \nвозраст студента: {School.age} \nкласс: {School.clas}'
#
#     def lst_lessons(self):
#         return f'\nСписок предметов (понедельник): \n{School.lessons}'
#
# a1 = School()
# print(a1.info())
# print(a1.lst_lessons())


# class Book:
#     title = 'Взлом английского языка'
#     author = 'Ильгиз Сабиров'
#     year = 2021
#     genre = 'Учеба'
#
#     def details(self):
#         return f'\ntitle: {Book.title} \nauthor: {Book.author} \nyear: {Book.year} \ngenre: {Book.genre}'
#
#     def short(self):
#         return f'\ntitle: {Book.title} \nauthor: {Book.author}'
#
#     def year_info(self):
#         return f'\nYear: {Book.year}'
#
# a2 = Book()
# print(a2.details())
# print(a2.short())
# print(a2.year_info())


# class Planet:
#     name = 'Earth'
#     radius = '6731 км'
#     mass = '5 976 000 000 000 000 000 000 000 кг'
#     distance_from_sun = '150 млн км'
#     day_length = '24 h'
#
#     def name_info(self):
#         return f'\nname: {Planet.name}'
#
#     def size(self):
#         return f'\nradius: {Planet.radius} \nmass: {Planet.mass}'
# 
#     def orbit(self):
#         return f'\ndistance_from_sun: {Planet.distance_from_sun}'
#
#     def day(self):
#         return f'day: {Planet.day_length}'
#
#     def full(self):
#         return f'\nname: {Planet.name} \nradius: {Planet.radius} \nmass: {Planet.mass} \ndistance_from_sun: {Planet.distance_from_sun} day_length: {Planet.day_length}'
#
# a3  = Planet()
# print(a3.name_info())
# print(a3.size())
# print(a3.orbit())
# print(a3.day())
# print(a3.full())



# class Restaurant:
#     name = 'Basilic'
#     cuisine = 'French'
#     rating = '3.1/5'
#     address = 'Ю. Абдрахманова 177'
#     opening_hours = 'с 7:00 до 23:00'
#
#     def basic(self):
#         return f'\nname: {Restaurant.name} \ncuisine: {Restaurant.cuisine}'
#
#     def rating_info(self):
#         return f'\nrating: {Restaurant.rating}'
#
#     def location(self):
#         return f'\nlocation: {Restaurant.address}'
#
#     def hours(self):
#         return f'\nhours: {Restaurant.opening_hours}'
#
#     def all(self):
#         return f'\nname: {Restaurant.name} \ncuisine: {Restaurant.cuisine} \nrating: {Restaurant.rating} \nlocation: {Restaurant.address} \nhours: {Restaurant.opening_hours}'
#
#
# a4 = Restaurant()
# print(a4.basic())
# print(a4.rating_info())
# print(a4.location())
# print(a4.hours())
# print(a4.all())



# class Laptop:
#     brand = 'HP'
#     model = 'Victus by HP Gaming Laptop'
#     cpu = 'Ryzen 5 7535 hs'
#     ram = '8 Gb'
#     storage  = '512 Gb'
#
#     def main(self):
#         return f'\nmodel: {Laptop.model} \nRAM: {Laptop.ram}'
#
#     def cpu_info(self):
#         return f'\nCPU: {Laptop.cpu}'
#
#     def storage_info(self):
#         return f'\nstorage: {Laptop.storage}'
#
#     def full(self):
#         return f'\nmodel: {Laptop.model} \nbrand: {Laptop.brand} \nRAM: {Laptop.ram} \nCPU: {Laptop.cpu} \nstorage: {Laptop.storage}'
#
# a5 = Laptop()
# print(a5.main())
# print(a5.cpu_info())
# print(a5.storage_info())
# print(a5.full())



# class NumberCollector:
#     # a = []
#
#     def collect(self):
#         a = []
#         while True:
#             t = input('Ведите число (stop для завершения): ')
#             if t == 'stop':
#                 break
#             try:
#                 num = int(t)
#                 a.append(num)
#
#             except ValueError:
#                 return 'error'
#
#         return a
#
# a1 = NumberCollector()
# print(a1.collect())



# class TodoList:
#     def run(self):
#         self.tasks = []
#
#         while True:
#             choice = input('''1: append
#             2: list
#             3: exit''')
#
#             if choice == '1':
#                 task = input('Ввыдите задачу: ')
#                 self.tasks.append(task)
#
#             elif choice == '2':
#                 return self.tasks
#
#             elif choice == '3':
#                 break
#
#             else:
#                 return 'error'
#
# a2 = TodoList
# a2.run()



# class Person:
#     def __init__(self, name, age, city):
#         self.name  = name
#         self.age = age
#         self.city = city
#
#     def stap(self):
#         return f'10 шагов вперед {self.name}'
#
#     def wakeup(self):
#         return f'get up 7 oclock and go to city {self.city}'
#     def chack(self):
#         return f'how old are you {self.age}'
#
#
# person = Person('Arsen', 17, 'Bishkek')
#
# print(person.stap())
# print(person.wakeup())
# print(person.chack())


# задание 1
# class Student:
#     def __init__(self, name, age, clas):
#         self.name = name
#         self.age = age
#         self.clas = clas
#
#     def info(self):
#         return f'name: {self.name} \nage: {self.age} \nclas: {self.clas}'
#
# a1 = Student('Aslan', 16, '10-E')
# print(a1.info())



# задание 2
# class Product:
#     def __init__(self, name, price: int, quantity: int):
#         self.name = name
#         self.price = price
#         self.quantity = quantity
#
#     def total_price(self):
#         i = self.price * self.quantity
#         return f'Название товара: {self.name} \nцена: {self.price} \nколичество: {self.quantity} \nобщая стоимость: {i}'
#
# a2 = Product('Aple', 50, 8)
# print(a2.total_price())



# задание 3
# class PhoneContacts:
#     def __init__(self, name, num_phone):
#         self.name = name
#         self.num_phone = num_phone
#
#     def display(self):
#         return f'name: {self.name}, phone number: {self.num_phone}'
#
# a3 = PhoneContacts('aslan', '0704 31 31 32')
# print(a3.display())


# class User:
#     def __init__(self, name, age, email):
#         self.name = name
#         self.age = age
#         self.email = email
#
#     def info(self):
#         return f'name: {self.name}, age: {self.age}, email: {self.email}'
#
#     def is_adult(self):
#         if self.age < 18:
#             return False
#         else:
#             return True
#
#     def change_email(self, new_email):
#         self.email = new_email
#         return self.email
#
# a1 = User('Aslan', 16, 'Email')
# print(a1.info())
# print(a1.is_adult())
# print(a1.change_email('new_email'))



# class Car:
#     def __init__(self, brand, model, year:int, color):
#         self.brand = brand
#         self.model = model
#         self.year = year
#         self.color = color
#
#     def info(self):
#         return f'brand: {self.brand}, model: {self.model}, year: {self.year}, color: {self.color}'
#
#     def repaint(self, new_color):
#         self.color = new_color
#         return self.color
#
#     def age(self):
#         a = 2025 - self.year
#         return f'Автомобилю {a} лет'
#
# a3 = Car('BMW', 'BMW m5', 2018, 'black')
# print(a3.info())
# print(a3.repaint('red'))
# print(a3.age())



# class Movie:
#     def __init__(self, title, year, rating:int):
#         self.title = title
#         self.year = year
#         self.rating = rating
#
#     def info(self):
#         return f'title: {self.title}, year: {self.year}, rating: {self.rating}'
#
#     def is_good(self):
#         if self.rating >= 7:
#             return 'хороший фильм'
#
#         else:
#             return 'обычный'
#
#     def update_rating(self, new_rating):
#         self.rating = new_rating
#         return self.rating
#
# a4 = Movie('Minecraft', 2024, 8)
# print(a4.info())
# print(a4.is_good())
# print(a4.update_rating(6))