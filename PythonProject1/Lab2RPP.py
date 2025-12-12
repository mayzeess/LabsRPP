import numpy as np


def generate_matrix(n, m, min_val=-10, max_val=11):
    return np.random.randint(min_val, max_val, (n, m))


def max_abs_sum(matrix):
    abs_sums = np.sum(np.abs(matrix), axis=0)
    return np.argmax(abs_sums)


def element_min(matrix, col_index):
    return np.min(matrix[:, col_index])


def save_results_to_file(matrix, col_index, min_element,
                         filename="D:\\для учебы\\2 курс 4 семестр\\файлы\\results.txt"):
    with open(filename, "w") as file:
        file.write("Исходная матрица:\n")
        file.write(np.array2string(matrix) + "\n\n")
        file.write(f"Индекс столбца с максимальной суммой модулей: {col_index}\n")
        file.write(f"Наименьший элемент в этом столбце: {min_element}\n")


def main():
    n, m = 5, 5
    matrix = generate_matrix(n, m)

    max_sum_col = max_abs_sum(matrix)
    min_element = element_min(matrix, max_sum_col)

    save_results_to_file(matrix, max_sum_col, min_element)

    print("Исходная матрица:")
    print(matrix)
    print(f"Индекс столбца с максимальной суммой модулей: {max_sum_col}")
    print(f"Наименьший элемент в этом столбце: {min_element}")


if __name__ == "__main__":
    main()
