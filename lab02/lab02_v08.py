# ВХОДНЫЕ ДАННЫЕ:
# Список целых чисел и номер заявки.

# ВЫХОДНЫЕ ДАННЫЕ:
# True или False, либо список повторяющихся номеров.

# АЛГОРИТМ:
# 1. Добавить номер в список.
# 2. Удалить одно совпадение, если номер существует.
# 3. Проверить наличие номера.
# 4. Найти повторяющиеся номера.
# 5. Отсортировать их по возрастанию.


def add_number(numbers, num):
    numbers.append(num)
    return True

def delete_number(numbers, num):
    if num in numbers:
        numbers.remove(num)
        return True
    return False

def has_number(numbers, num):
    return num in numbers

def get_duplicates(numbers):
    result = []

    for num in numbers:
        if numbers.count(num) >= 2:
            if num not in result:
                result.append(num)
    result.sort()
    return result

# ПРОВЕРКА №1

numbers = [12, 12, 15]

print("Проверка №1")
print("Удалить 12:", delete_number(numbers, 12))
print("Есть 12:", has_number(numbers, 12))
print("Повторы:", get_duplicates(numbers))
print("Удалить 12:", delete_number(numbers, 12))
print("Есть 12:", has_number(numbers, 12))

# ПРОВЕРКА №2

numbers = []

print("\nПроверка №2")

print("Удалить 0:", delete_number(numbers, 0))

results = []

for num in [2, 0, 2, 0]:
    results.append(add_number(numbers, num))

print("Добавления:", results)
print("Повторы:", get_duplicates(numbers))

# ПРОВЕРКА №3

numbers = [7, 7, 7]

print("\nПроверка №3")
print("Удалить 7:", delete_number(numbers, 7))
print("Оставшийся список:", numbers)
print("Повторы:", get_duplicates(numbers))

