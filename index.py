import multiprocessing as mp
import numpy as np
import time


def multiply_row(args):
    row, matrix_b = args
    return np.dot(row, matrix_b)


if __name__ == "__main__":

    matrix_a = np.array([
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ])

    matrix_b = np.array([
        [9, 8, 7],
        [6, 5, 4],
        [3, 2, 1]
    ])

    start_time = time.time()

    with mp.Pool(processes=3) as pool:
        result = pool.map(
            multiply_row,
            [(row, matrix_b) for row in matrix_a]
        )

    result_matrix = np.array(result)

    end_time = time.time()

    print("Matrix A:")
    print(matrix_a)

    print("\nMatrix B:")
    print(matrix_b)

    print("\nResult Matrix:")
    print(result_matrix)

    print(
        f"\nExecution Time: "
        f"{end_time - start_time:.6f} seconds"
    )