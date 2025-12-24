try:
    word1 = int(input('write first num: '))
    word2 = int(input('write second num: '))
    print(word1 // word2)
except ValueError as e:
   print(e)
   print(type(e))
except ZeroDivisionError:
    print('error, division zero')
else:
    print('good')
finally:
    print('работает в любом случае')



def divide(first_num: int, second_num: int):
    try:
        print(first_num // second_num)
    except ZeroDivisionError:
        print('нельзя делить на ноль')
        raise ZeroDivisionError('Так делать нельзя вот тебе ошибка')
    else:
        print('success')

divide(6, 2)

