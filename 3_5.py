import sys


def main():
    if len(sys.argv) < 2:
        print("Ошибка: не указаны элементы массива")
        print("Использование: python 3_5.py эл1 эл2 эл3 ...")
        return
    
    try:
        array = [int(arg) for arg in sys.argv[1:]]
    except ValueError:
        print("Ошибка: все элементы должны быть целыми числами")
        sys.exit()

    print(f"Исходный массив: {array}")
    

    neg_pairs = [(array[i], array[i+1]) for i in range(len(array)-1) if array[i] < 0 and array[i+1] < 0]
    if neg_pairs:
        print("Пары отрицательных чисел:", ' '.join(str(pair) for pair in neg_pairs))
    else:
        print("Нет пар отрицательных чисел")
    
    unique_array = list(set(array))
    print(f"Массив после удаления повторяющихся чисел: {unique_array}")
    


if __name__ == "__main__":
    main()