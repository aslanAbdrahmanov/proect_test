# string = "11212"
# print(string.isnumeric())
# number = int(string)
# print(type(number))


# string = "hello"
# print(string.isnumeric())
# number = int(string) # ValueError
# print(number)


# print(10 / 0) # ZeroDivisionError
# my_list = [1,2,3,4]
# print(my_list[4]) # IndexError

# try:
#     my_list = [1, 2, 3, 4]
#     print(my_list[4])
# except IndexError:
#     print("Ошибка: вы вышли за диапазон листа")

#
#
# try:
#     x = int(input("Введите число: "))
# except ValueError:
#     print("Это не число")


# try:
#     word = int(input("Введите первое число: "))
#     word2 = int(input("Введите второе число: "))
#     print(word // word2)
# except: # это ловит ВСЕ ошибка которые есть, НО ПИСАТЬ ТАК НЕ ЖЕЛАТЕЛЬНО
#     print("Ошибка")


# try:
#     a = 10
#     b = 5
#     c  = a/ b
#     print(c)
# except ZeroDivisionError:
#     print("10 не делиться на 0")
#
# except:
#     print("напишите цифру")


# try:
#     num = int(input("Введите число: "))
#     num2 = int(input("Введите число: "))
#     print(num // num2)
# except (ValueError, ZeroDivisionError, IndexError):
#     print('error!!!')


try:
    num = int(input("Введите число: "))
    num2 = int(input("Введите число: "))
    print(num // num2)
    a = [1, 2]
    print(a[int(input())])
except ZeroDivisionError:
    print('деление на 0!!!')
except ValueError:
    print('ошибка при значении!!')
except:
    print('другая ошибка!!')