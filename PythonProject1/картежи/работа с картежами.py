# tuple() - картеж - неизменяемый тип
lst = (1,2,3,4,5,6,7)

# lst[0] - 9 это ошибка

tom = (13, 'Tom')

numbers = (2,3,5,1,[1,2])
numbers[4].append(4)
numbers[4].remove(1)
print(numbers)

name, age, company, positions = ('Tom', 19, 'Google', 'DevOps')
print(name)
print(age)
print(company)
print(positions)

print(numbers[0:3])

#можно не использовать скобки
jack = 'Tom', 12, 90, [1,2,3], True
print(type(jack))
b = list(jack)
print(b)

action = ('Tom', 22, 'Google')
for i in action:
    print(i)
