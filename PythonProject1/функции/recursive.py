
# def say(n):
#     print(f'hello {n}')
#
# say('Aslan')
#
# def hello(nm):
#     if nm == 0: #базовый случай (условие остановки)
#         return
#
#     print('hrello', nm)
#     return hello(nm - 1) # вызов

# hello(5)

# def func_a(n):
#     if n > 0:
#         print('A:', n )
#         func_b(n-1)
#
# def func_b(n):
#     if n > 0:
#         print('B:', n )
#         func_a(n-1)
#
# func_a(11)





































# def main(a):
#     if a == 1:
#         return 1
#     return a * main(a - 1)
#
# print(main(5))


# def countdown(n):
#     if n == 0:
#         print("Старт!")
#         return
#     else:
#         print(n)
#     return countdown(n-1)
#
# countdown(5)


# def sum_list(lst):
#     a = 0
#     if a > 0:
#         return a
#     else:
#         print(sum(lst))
#         a += 1
#     return sum_list(lst[::-1])
#
# sum_list([1,2,4,6,5,4,3,5,6])


# def sum_list(lst):
#     if not lst:
#         return 0
#     return lst[0] + sum_list(lst[1:])
#
# print(sum_list([2,4,5,2,4,3,7]))


#     return a * power(a, b - 1)
# def is_palindrome(n):
#     a = ''
#     for i in n.lower():
#         if i.isalnum():
#             a += i
#     l = a[::-1]
#     if a == l:
#         return True
#     else:
#         return False
#

# def power(a, b):
#     if b == 0:
#         return 1
#
# print(power(2,2))

# print(is_palindrome('1221'))


# def gcd(a, b):
#     t = a % b
#     if a % b == 0:
#         return a / b
#     else:
#         return gcd(a, b / t)
#
# print(gcd(48, 18))


# def is_sorted(lst):
#     if len(lst) < 2:
#         return True
#
#     if lst[0] > lst[1]:
#         return False
#
#     return is_sorted(lst[1:])
#
#
# print(is_sorted([1,2,3,4,5]))



# def reverse_number(n, result = 0):
#     if n == 0:
#         return result
#     else:
#         num = n % 10
#         return reverse_number(n // 10, result * 10 + num)
#
# print(reverse_number(12345))




#1
# def max_num(n, result=0):
#     if n == 0:
#         return result
#     else:
#         return max_num(n // 10, result + 1)
#
# print(max_num(12345))

#2
# def sum_n(n, result=0):
#     if n == 0:
#         return result
#     else:
#         num = n % 10
#         return sum_n(n // 10, result + num)
#
# print(sum_n(1234))

#3
# def max_int(n):
#     if len(n) == 1:
#         return n[0]
#     else:
#         a = max_int(n[1:])
#         if n[0] > a:
#             return n [0]
#         else:
#             return a
# print(max_int([1,2,9,3,4]))

#4
# def found_vowels(n):
#     a = 'аоэеиыуюяАОЭЕИЫУЮЯ'
#     if n[0] in a:
#         return 1 + found_vowels(n[1:])
#     else:
#         return 1 + found_vowels(n[1:])
#
# print(found_vowels('привет'))


#5
# def reverse_number(n, result = 0):
#     if n == 0:
#         return result
#     else:
#         num = n % 10
#         return reverse_number(n // 10, result * 10 + num)
#
# print(reverse_number(12345))