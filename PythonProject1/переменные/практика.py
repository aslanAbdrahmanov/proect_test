name = input("Как вас завут? ")
old = int(input("Сколько вам лет? "))
month = old * 12
weeks = month * 4
days = weeks * 7
print(f"Привет, {name}!")
print(f"Ты прожил: ")
print(f"- {month} месяцев")
print(f"- {weeks} недель")
print(f"- {days} дней")
