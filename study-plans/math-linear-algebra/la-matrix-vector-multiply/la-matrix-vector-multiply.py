import numpy as np

def matrix_vector_multiply(A: list, x: list) -> np.ndarray:
    A = np.asarray(A)
    x = np.asarray(x)
    m, n = len(A), len(A[0])

    y = np.zeros(m, dtype=float)
    for i in range(m):
        y[i] = np.dot(A[i], x)
        
    return np.asarray(y, dtype=float)