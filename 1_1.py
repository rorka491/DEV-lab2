import sys

try:
    user_input = list(map(int, input("Введите 3 числа через пробел: ").split(' ')))
    if len(user_input) > 3:
        raise
except:
    print('Ошибка ввода')
    sys.exit()


print(min(user_input))

