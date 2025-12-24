#область видемости переменных
def my_func():
    x = 10# это локальная переменная которая может работать внутри этой функции
    print(x)

my_func()
# print(x) # it is ERROR

z = 9 # это глобальная переменная
def my_func2():
    global z # ключевое слово которая переименует переменную НАВСЕГДА
    z = 5

my_func2()
print(z)

y = 99
def num():
    y = 89
    print(y)

num()
print(y)
