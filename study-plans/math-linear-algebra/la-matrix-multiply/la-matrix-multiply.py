import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)

    return np.dot(A, B)