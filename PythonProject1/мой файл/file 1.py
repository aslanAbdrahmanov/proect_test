# import pygame
# import random
# import sys
#
# # Инициализация pygame
# pygame.init()
#
# # Размеры окна
# WIDTH, HEIGHT = 600, 400
# CELL_SIZE = 20
#
# # Цвета
# WHITE = (255, 255, 255)
# GREEN = (0, 200, 0)
# RED = (200, 0, 0)
# BLACK = (0, 0, 0)
#
# # Создание окна
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Змейка")
#
# # Настройка таймера
# clock = pygame.time.Clock()
# FPS = 10
#
# # Шрифт
# font = pygame.font.SysFont(None, 36)
#
# def draw_snake(snake):
#     for segment in snake:
#         pygame.draw.rect(screen, GREEN, (*segment, CELL_SIZE, CELL_SIZE))
#
# def draw_food(food_pos):
#     pygame.draw.rect(screen, RED, (*food_pos, CELL_SIZE, CELL_SIZE))
#
# def show_score(score):
#     text = font.render(f"Счёт: {score}", True, WHITE)
#     screen.blit(text, (10, 10))
#
# def game_over(score):
#     screen.fill(BLACK)
#     text = font.render(f"Игра окончена! Счёт: {score}", True, WHITE)
#     screen.blit(text, (WIDTH // 2 - 120, HEIGHT // 2 - 20))
#     pygame.display.flip()
#     pygame.time.wait(3000)
#     pygame.quit()
#     sys.exit()
#
# def main():
#     snake = [(100, 100), (80, 100), (60, 100)]
#     direction = (CELL_SIZE, 0)
#     food = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))
#     score = 0
#
#     while True:
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 pygame.quit()
#                 sys.exit()
#
#             # Управление
#             elif event.type == pygame.KEYDOWN:
#                 if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
#                     direction = (0, -CELL_SIZE)
#                 elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
#                     direction = (0, CELL_SIZE)
#                 elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
#                     direction = (-CELL_SIZE, 0)
#                 elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
#                     direction = (CELL_SIZE, 0)
#
#         # Обновление позиции змейки
#         new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
#
#         # Проверка на столкновения
#         if (new_head in snake or
#             new_head[0] < 0 or new_head[0] >= WIDTH or
#             new_head[1] < 0 or new_head[1] >= HEIGHT):
#             game_over(score)
#
#         snake.insert(0, new_head)
#
#         # Проверка на еду
#         if new_head == food:
#             score += 1
#             food = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))
#         else:
#             snake.pop()
#
#         # Отрисовка
#         screen.fill(BLACK)
#         draw_snake(snake)
#         draw_food(food)
#         show_score(score)
#         pygame.display.flip()
#         clock.tick(FPS)
#
# if __name__ == "__main__":
#     main()





























# 🎓 Система управления студентами (только с @property)

# ---------- Класс Person ----------
# class Person:
#     def _init_(self, name, age):
#         self._name = name
#         self._age = age
#
#     @property
#     def name(self):
#         return self._name
#
#     @name.setter
#     def name(self, value):
#         if not value:
#             raise ValueError("Имя не может быть пустым")
#         self._name = value
#
#     @property
#     def age(self):
#         return self._age
#
#     @age.setter
#     def age(self, value):
#         if value < 0:
#             raise ValueError("Возраст не может быть отрицательным")
#         self._age = value
#
#
# # ---------- Класс Student ----------
# class Student(Person):
#     def _init_(self, name, age):
#         super()._init_(name, age)
#         self._grades = {}  # оценки по предметам, например {"Python": [88, 90]}
#
#     @property
#     def grades(self):
#         return self._grades
#
#     def add_grade(self, course_name, grade):
#         if course_name not in self._grades:
#             self._grades[course_name] = []
#         self._grades[course_name].append(grade)
#
#     @property
#     def average_grade(self):
#         """Вычисляем средний балл студента"""
#         all_grades = [g for grades in self._grades.values() for g in grades]
#         return sum(all_grades) / len(all_grades) if all_grades else 0
#
#     def show_grades(self):
#         print(f"Оценки студента {self.name}:")
#         for subject, grades in self._grades.items():
#             avg = round(sum(grades) / len(grades), 2)
#             print(f" - {subject}: {grades} (средний {avg})")
#
#
# # ---------- Класс Course ----------
# class Course:
#     def _init_(self, name, teacher):
#         self._name = name
#         self._teacher = teacher
#         self._students = []
#
#     @property
#     def name(self):
#         return self._name
#
#     @property
#     def teacher(self):
#         return self._teacher
#
#     @property
#     def students(self):
#         return self._students
#
#     def add_student(self, student):
#         if student not in self._students:
#             self._students.append(student)
#
#     def show_students(self):
#         print(f"\n📘 Курс: {self._name} (преподаватель: {self._teacher})")
#         for s in self._students:
#             print(f" - {s.name}, средний балл: {s.average_grade}")
#
#
# # ---------- Класс School ----------
# class School:
#     def _init_(self):
#         self._students = []
#         self._courses = []
#
#     @property
#     def students(self):
#         return self._students
#
#     @property
#     def courses(self):
#         return self._courses
#
#     def add_student(self, student):
#         self._students.append(student)
#
#     def add_course(self, course):
#         self._courses.append(course)
#
#     def show_students(self):
#         print("\n🎓 Все студенты:")
#         for s in self._students:
#             print(f" - {s.name}, средний балл: {s.average_grade}")
#
#     def show_courses(self):
#         print("\n📚 Курсы:")
#         for c in self._courses:
#             print(f" - {c.name} (преподаватель: {c.teacher})")
#
#     def show_rating(self):
#         print("\n🏆 Рейтинг студентов:")
#         sorted_students = sorted(self._students, key=lambda s: s.average_grade, reverse=True)
#         for s in sorted_students:
#             print(f" - {s.name}: {s.average_grade}")
#
#
# # ---------- Пример работы ----------
# if __name__ == "_main_":
#     # создаём курсы
#     math = Course("Математика", "Петров")
#     python = Course("Python", "Иванов")
#
#     # создаём студентов
#     s1 = Student("Айсулуу", 20)
#     s2 = Student("Бекзат", 21)
#     s3 = Student("Мээрим", 19)
#
#     # добавляем оценки
#     s1.add_grade("Математика", 95)
#     s1.add_grade("Python", 88)
#     s2.add_grade("Python", 70)
#     s3.add_grade("Математика", 90)
#
#     # создаём школу
#     school = School()
#     school.add_student(s1)
#     school.add_student(s2)
#     school.add_student(s3)
#     school.add_course(math)
#     school.add_course(python)
#
#     # добавляем студентов на курсы
#     math.add_student(s1)
#     math.add_student(s3)
#     python.add_student(s1)
#     python.add_student(s2)
#
#     # вывод информации
#     school.show_courses()
#     school.show_students()
#     school.show_rating()
#
#     print()
#     s1.show_grades()


from datetime import datetime


class Booking:
    """Класс, представляющий одно бронирование."""

    def __init__(self, имя_клиента, номер_комнаты, дата_заезда, дата_выезда, цена_за_ночь):
        self.имя_клиента = имя_клиента
        self.номер_комнаты = номер_комнаты
        self.дата_заезда = datetime.strptime(дата_заезда, "%Y-%m-%d")
        self.дата_выезда = datetime.strptime(дата_выезда, "%Y-%m-%d")
        self.цена_за_ночь = float(цена_за_ночь)

    def количество_дней(self):
        """Вычисляет количество дней проживания."""
        return (self.дата_выезда - self.дата_заезда).days

    def стоимость(self):
        """Вычисляет общую стоимость проживания."""
        return self.количество_дней() * self.цена_за_ночь

    def __str__(self):
        return (f"Клиент: {self.имя_клиента}, Комната: {self.номер_комнаты}, "
                f"Заезд: {self.дата_заезда.date()}, Выезд: {self.дата_выезда.date()}, "
                f"Цена за ночь: {self.цена_за_ночь:.2f}, Стоимость: {self.стоимость():.2f} руб.")


class Hotel:
    """Класс для управления всеми бронированиями."""

    def __init__(self):
        self.бронирования = []

    def добавить_бронирование(self):
        """Добавляет новое бронирование."""
        имя = input("Введите имя клиента: ")
        номер = input("Введите номер комнаты: ")
        дата_заезда = input("Введите дату заезда (в формате ГГГГ-ММ-ДД): ")
        дата_выезда = input("Введите дату выезда (в формате ГГГГ-ММ-ДД): ")
        цена = input("Введите цену за ночь: ")

        бронирование = Booking(имя, номер, дата_заезда, дата_выезда, цена)
        self.бронирования.append(бронирование)
        print("✅ Бронирование успешно добавлено!\n")

    def показать_бронирования(self):
        """Показывает все текущие бронирования."""
        if not self.бронирования:
            print("❌ Бронирований пока нет.\n")
        else:
            print("📋 Текущие бронирования:\n")
            for b in self.бронирования:
                print(b)
            print()

    def отменить_бронирование(self):
        """Отменяет бронирование по имени клиента."""
        имя = input("Введите имя клиента для отмены бронирования: ")
        найдено = False
        for b in self.бронирования:
            if b.имя_клиента.lower() == имя.lower():
                self.бронирования.remove(b)
                найдено = True
                print(f"🗑 Бронирование клиента {имя} отменено.\n")
                break
        if not найдено:
            print("❌ Бронирование с таким именем не найдено.\n")

    def анализ(self):
        """Проводит аналитику по всем бронированиям."""
        if not self.бронирования:
            print("❌ Нет данных для анализа.\n")
            return

        общее_колво = len(self.бронирования)
        общая_стоимость = sum(b.стоимость() for b in self.бронирования)
        ср_стоимость = общая_стоимость / общее_колво
        ср_длительность = sum(b.количество_дней() for b in self.бронирования) / общее_колво

        print("📊 Аналитика по бронированиям:")
        print(f"— Общее количество бронирований: {общее_колво}")
        print(f"— Общая стоимость всех бронирований: {общая_стоимость:.2f} руб.")
        print(f"— Средняя стоимость одного бронирования: {ср_стоимость:.2f} руб.")
        print(f"— Средняя длительность проживания: {ср_длительность:.1f} дней\n")


def меню():
    """Основное меню программы."""
    отель = Hotel()

    while True:
        print("🏨 Система бронирования отеля")
        print("1. Добавить бронирование")
        print("2. Показать бронирования")
        print("3. Отменить бронирование")
        print("4. Анализ бронирований")
        print("5. Выход")

        выбор = input("Выберите действие (1–5): ")

        if выбор == "1":
            отель.добавить_бронирование()
        elif выбор == "2":
            отель.показать_бронирования()
        elif выбор == "3":
            отель.отменить_бронирование()
        elif выбор == "4":
            отель.анализ()
        elif выбор == "5":
            print("👋 До свидания!")
            break
        else:
            print("❌ Неверный выбор, попробуйте снова.\n")


# if __name__ == "__main__":
#     меню()