import sys

try:
    user_input = list(map(int, input("Введите 3 числа через пробел: ").split(' ')))
    if len(user_input) > 3: 
        raise
except:
    print('Ошибка ввода')
    sys.exit()

for el in user_input:
    if 1 <= el <= 50:
        print(el)


    
