# class BankAccount:
#     # Атрибуты: name, bank_name, balance
#     # Методы: пополнение, снятие, информация о пользователе, проверка баланса, выход
#
#     def __init__(self, name: str, bank_name: str, balance: int):
#         self.name = name
#         self.bank_name = bank_name
#         self.balance = balance
#         print('Здравствуйте, приветствуем вас в нашем банке!')
#
#     def plus_balance(self):
#         try:
#             amount = int(input('Введите сумму пополнения: '))
#             if amount <= 0:
#                 return 'Сумма должна быть больше нуля.'
#             self.balance += amount
#             return f'Баланс пополнен на {amount} сом, ваш текущий баланс: {self.balance} сом.'
#         except ValueError:
#             return 'Ошибка: нужно вводить только цифры.'
#
#     def minus_balance(self):
#         try:
#             amount = int(input('Введите сумму, которую хотите снять: '))
#             if amount <= 0:
#                 return 'Сумма должна быть больше нуля.'
#             if amount <= self.balance:
#                 self.balance -= amount
#                 return f'Вы успешно сняли {amount} сом. Текущий баланс: {self.balance} сом.'
#             else:
#                 return 'На вашем балансе недостаточно средств.'
#         except ValueError:
#             return 'Ошибка: нужно вводить только цифры.'
#
#     def info_user(self):
#         return f'Имя пользователя: {self.name}, баланс: {self.balance} сом, банк: {self.bank_name}.'
#
#     def info_balance(self):
#         return f'Ваш текущий баланс: {self.balance} сом.'
#
#     def exit(self):
#         return 'Вы вышли из системы.'
#
#     def type_operation(self):
#         choice = input(f'''
# Выберите тип операции:
# 1 - Пополнить счет
# 2 - Снять деньги
# 3 - Информация о пользователе
# 4 - Выход из системы
# 5 - Проверка баланса
# Введите цифру операции: ''')
#         if choice == '1':
#             return self.plus_balance()
#         elif choice == '2':
#             return self.minus_balance()
#         elif choice == '3':
#             return self.info_user()
#         elif choice == '4':
#             return self.exit()
#         elif choice == '5':
#             return self.info_balance()
#         else:
#             print('Нет такой операции, попробуйте снова.')
#             return self.type_operation()
#
#
# # Создаем пользователя
# a3 = BankAccount('Aslan', 'MBank', 12000)
#
# # Основной цикл
# while True:
#     result = a3.type_operation()
#     print(result)
#     if result == 'Вы вышли из системы.':
#         break