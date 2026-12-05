# Входные данные :
# start, end - целые чиcла .
# registered - список номеров .

# Входные данные:
# Список отсутствующих номеров .

# Входные данные :
# Потому что функция может найти несколько отсутствующих номеров .

# Алгоритм :
# 1. Создать пустой список missing.
# 2. Перебрать все числа от start до end .
# 3. Проверить, отсутсвует ли число в registered.
# 4. Если числа нет в registered добавить его в append .
# 5. Вернуть готовый список missing .


def missing_ids(start, end, registered):
    missing = []

    for i in range (start, end + 1):
        if i not in registered:
            missing.append(i)

    return missing

print(missing_ids(10, 15, [10, 12, 15]))

print(missing_ids(4, 5, [4, 5]))

print(missing_ids(1, 6, [1, 2, 4, 6]))
 
