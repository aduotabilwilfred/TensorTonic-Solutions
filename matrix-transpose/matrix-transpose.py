import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    matrix = np.array(A)
    row, col = matrix.shape

    matrix_T = np.zeros((col, row))
    for i in range(row):
        for j in range(col):
            matrix_T[j, i] = matrix[i, j]
    return matrix_T
