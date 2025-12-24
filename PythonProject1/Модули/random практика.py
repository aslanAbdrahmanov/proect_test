# import random
# a = 0
# while True:
#     num1 = random.choices(range(10), k=3)
#     print(f"Результат: {num1} ")
#     a += 1
#     if num1 == [0, 0, 0] and a == 543775 :
#             print(f'джекпот, попыток ушло {a}')
#             break
#     else:
#         print(f"Попробуй ещё раз!\n попыток ушло {a}")


import random

human = ['man', 'woman']
male_names = ['Aslan', 'Akdil', 'Nurislam']
female_names = ['Sumaya', 'Anna', 'Maria']

gender = random.choice(human)

if gender == 'man':
    name = random.choice(male_names)
else:
    name = random.choice(female_names)

print(f'{gender}, его имя {name}')
