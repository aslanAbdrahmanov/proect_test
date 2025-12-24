import random

num = 3.15
n1 = round(num)

number = random.random() # выводит случайные числа от 0 до 1, с 16 числами после 0
number1 = random.randint(0, 10) #
number2 = random.uniform(1.3, 4.8) #
lst = ['a', 'b', 'c', 'd']
lst1 = random.choice(lst) #
lst2 = random.choices(lst, k=1) #
num1 = random.sample(range(10), 4)
random.shuffle(lst)
print(lst)