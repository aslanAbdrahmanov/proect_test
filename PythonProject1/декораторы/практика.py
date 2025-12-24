# задание 1
# напишите декоратор который считает, сколько раз вызвалась функция.

# задание 2
# создайте декоратор которы при ошибка повторяет функцию n раз.

# задание 3
# создайте декоратор, который проверяет что все числовые аргументы функции положительные.


# 1
def count_calls(func):
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper


@count_calls
def greet(name):
    print(f"Hello, {name}!")

greet('Panda')
greet('Messi')
print(f"функция вызывалась {greet.calls} раз")


# 2
def retry(n):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for i in range(n):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Попытка {i + 1} не удалась: {e}")
            return f"Функция '{func.__name__}' не выполнена успешно после {n} попыток"
        return wrapper
    return decorator

@retry(3)
def risky_division(a, b):
    return a / b
print(risky_division(10, 0))