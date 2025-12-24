#ложеннве функции
def outer():
    print('внешняя функция')

    def inner():
        print('внутренняя функция')

    inner()

outer()
#inner() - Ошибка, нельзя вызвать внутреннюю функцию их вне

def father(name):
    print('главная функция')
    age = 18

    def daughter():
        print(f'я дочь функции,my name is {name},I am  {age} years old')
    daughter()
father('Miya')

def f():
    x = 10
    def d():
        nonlocal x
        x = 5
        print(x)

    d()
    print(x)

