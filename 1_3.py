import sys

try:
    user_input = float(input('Введите число: '))
except:
    print('Ошибка ввода')
    sys.exit()



for el in range(1, 11):
    print(el * user_input)