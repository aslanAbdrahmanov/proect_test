# def sort(a):
#     print(f'до сортировки: {a}')
#     lenght = len(a)
#     for i in range(lenght):
#         for j in range(0, lenght-i-1):
#             match a[j] > a[j+1]:
#                 case True:
#                     temp = a[j]
#                     a[j] = a[j+1]
#                     a[j+1] = temp
#
#     print(f'после сортировки: {a}')
#
# a = [4,6,2,3,9,7,1,8]
# sort(a)


# def insertion_sort(arr):
#     lenght = len(arr)
#     for i in range(lenght):
#         for j in range(0, lenght-i-1):
#             match arr[j] > arr[j+1]:
#                 case True:
#                     temp = arr[j]
#                     arr[j] = arr[j+1]
#                     arr[j+1] = temp
#
#     print(f'{arr}')
#
# arr = [4,6,2,3,9,7,1,8]
# insertion_sort(arr)


# def sort(a):
#     print(f'до сортировки: {a}')
#     n = len(a)
#     for i in range(n):
#         for j in range(1, n-i-1):
#             match j % 2 != 0:
#                 case True:
#                     match (j + 1) % 2 != 0:
#                         case True:
#                             if a[j] > a[j + 1]:
#                                 temp = a[j]
#                                 a[j] = a[j+1]
#                                 a[j+1] = temp
#
#     print(f'после сортировки: {a}')
#
#
# a = [4, 6, 2, 3, 9, 7, 1, 8]
# sort(a)



# def find_number(lst):
#     a = input(f'Введите число: ')
#     if isinstance(a, int):
#         if a in lst:
#             print(f'Число {a} есть в списке')
#         else:
#             print(f'Число {a} нет в списке')
#     else:
#         a = int
#
# find_number([10, 5, 20, 3, 7])