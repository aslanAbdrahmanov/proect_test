# def select(func):
#     def output_func(*args, **kwargs):
#         print('*********')
#         func(*args, **kwargs)
#     return output_func
#
# @select
# def say_hello(name):
#     print(f'Hello {name}')
#
# say_hello('Aslan')

# def log(func):
#     def wrapper(*args, **kwargs):
#         print(f'Вызвана функция {func.__name__}, с аргументами {args}')
#         return func(*args, **kwargs)
#     return
#
# @log
# def add(x, y):
#     print(x + y)
#
# add(5, 9)

from dataclasses import dataclass

def select(func):
    def output_func(*args, **kwargs):
        print('**************')
        func(*args, **kwargs)
    return output_func


# @select
# def say_hello(name):
#     print(f'Hello {name}!')
#
# say_hello("Aslan")



def log(func):
    def wrapper(*args, **kwargs):
        print(f'Вызвана функция {func.__name__}, c аргументами {args}')
        return func(*args, **kwargs)
    return wrapper

# @log
# def add(x, y):
#     print(x + y)
#
# add(5, 9)


class Math:
    @staticmethod
    def add(a, b):
        return a + b

# print(Math.add(4,6))

class Circle:
    def __init__(self, radius):
        self.__radius = radius

    @property
    def area(self):
        return 3.14 * self.__radius ** 2

# circle = Circle(5)
# print(circle.area)


@dataclass
class Student:
    name: str
    age: int
    group: str

s = Student('Nurislam', 61, 'Python-backend')
print(s)