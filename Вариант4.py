def find_saddle_points(matrix):
    n = len(matrix)
    row_min = [min(row) for row in matrix]
    col_max = [max(matrix[i][j] for i in range(n)) for j in range(n)]

    result = []
    for i in range(n):
        for j in range(n):
            if matrix[i][j] == row_min[i] and matrix[i][j] == col_max[j]:
                result.append((matrix[i][j], i, j))
    return result


def read_matrix():
    n = int(input("Введите размер матрицы N: "))
    if n <= 0:
        raise ValueError("N должно быть положительным")
    print(f"Введите {n} строк по {n} чисел через пробел:")
    matrix = []
    for i in range(n):
        row = list(map(int, input().split()))
        if len(row) != n:
            raise ValueError(f"В строке {i + 1} должно быть {n} чисел")
        matrix.append(row)
    return matrix


def print_result(matrix):
    points = find_saddle_points(matrix)
    if not points:
        print("Седловых точек нет.")
        return
    print("Седловые точки:")
    for value, i, j in points:
        print(f"  значение {value}, строка {i}, столбец {j} "
              f"(нумерация с 1: строка {i + 1}, столбец {j + 1})")


def main():
    examples = [
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
        [[9, 8, 7], [6, 5, 4], [3, 2, 1]],
        [[1, 2], [3, 0]],
        [[5, 5], [5, 5]],
    ]
    for m in examples:
        print("Матрица:")
        for row in m:
            print("  ", row)
        print_result(m)
        print()

    print("=== Ввод своей матрицы ===")
    try:
        matrix = read_matrix()
        print_result(matrix)
    except ValueError as e:
        print(f"Ошибка ввода: {e}")
        print("Нужно вводить целые числа, строки должны быть длины N.")
    except EOFError:
        print("Ввод прерван.")
    except KeyboardInterrupt:
        print("\nПрограмма остановлена пользователем.")


if __name__ == "__main__":
    main()
