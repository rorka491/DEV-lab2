import sys


try:
    user_input = list(map(int, input("Введите последовательность чисел через пробел: ").split(' ')))
except ValueError:
    print('Ошибка ввода')
    sys.exit()


#Задание 1.4.1
i = 0
result = 0
while i < len(user_input):
    result += user_input[i]
    i += 1

print(result)

#Задание 1.4.2
i = 1
while i < len(user_input):
    i += 1

print(i)
