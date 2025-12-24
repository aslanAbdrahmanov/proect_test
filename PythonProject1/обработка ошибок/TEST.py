def super_tricky_data_processor(data_list, operation_type="complex", multiplier=2, divider=2, config= None):
    if config is None:
        config = {}
    config['processed'] = True

    if isinstance(data_list, list):
        print("Начинаем обработку списка...")
    else:
        return "Ошибка: ожидается список!"

    results = []

    for i in range(len(data_list)):
        try:
            item = data_list[i]

            if operation_type == "complex":
                processed_item = item * multiplier / divider
            elif operation_type == "simple":
                processed_item = item * multiplier
            else:
                raise ValueError("Неизвестный тип операции")

            results.append(f'{processed_item} +  дополнительный текст')

        except (ZeroDivisionError,TypeError) as e:
            print(f"Произошла ошибка: {e}")
            continue

    data_list.clear()
    data_list.extend([x * 10 for x in results])

    if len(results) > 5:
        return results
    else:
        return "Слишком мало результатов для возврата"


def tricky_helper(value, threshold=10):
    global global_counter
    global_counter += 1

    if value > threshold:
        return tricky_helper(value - 1)
    else:
        return value * 2


global_counter = 0

# Пример использования для тестирования
test_data = [1, 2, 3, 4, 5]

print("Запускаем хитрую функцию...")
result = super_tricky_data_processor(
    data_list=test_data,
    operation_type="complex",
    multiplier=10,
    divider=2
)
print(tricky_helper(15))
print(f"Результат: {result}")
print(f"Счетчик: {global_counter}")
print(f"Исходные данные после обработки: {test_data}")


# строка 50  "4" на 4
# строка 37  ([value, threshold=10]) на (value, threshold=10)
# строка 16  processed_item = (item * multiplier) / divider на processed_item = item * multiplier / divider
# строка 1   divider=0 на divider=2
# строка 29  data_list.extend(x * 10 for x in results) на data_list.extend([x * 10 for x in results])
# строка 11  for i in range(len(data_list) + 1): на for i in range(len(data_list)):
# строка 57  divider=0 на divider=2
# строка 22  results.append(processed_item + " дополнительный текст") на results.append(f'{processed_item} +  дополнительный текст')
# строка def super_tricky_data_processor(data_list, operation_type="complex", multiplier=2, divider=2, config={}): на def super_tricky_data_processor(data_list, operation_type="complex", multiplier=2, divider=2, config= None):
# строка 61 вызов функции
# строка 6 if (data_list) is list: на if isinstance(data_list, list):