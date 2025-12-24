class Dog:
    b = 23 # атрибуты класса
    def __init__(self, name, age):
        self.name = name # атрибуты экземпляра
        self.age = age
    def bark(self):
        return f'{self.name}гав гав!'

    def walk(self):
        return f'{self.name}собака гуляет!'
    def info(self):
        return f'name: {self.name}, age: {self.age}'

ball = Dog('Шарик', 4)
rex = Dog('Рекс', 3)
print(ball.bark())
print(rex.bark())
print(ball.walk())
print(rex.walk())
print(ball.info())
print(rex.info())

a1 = Dog
print(hasattr(a1, 'b')) # узнает есть ли такой атрибут у экземпляра
setattr(a1, 'b', 43) # присваивает новое значение атрибуту
print(getattr(a1, 'b')) # получает значение экземпляра
delattr(a1, 'a') # удаляет атрибут экземпляра
print(hasattr(a1, 'a'))

class MyClass:

    def __init__(self, balance: int):
        self.balance = balance

    def get(self):
        return self.balance

a = MyClass(5)
print(a.__dict__)
a.name = 'aslan'
a.age = 19
print(a.__dict__)