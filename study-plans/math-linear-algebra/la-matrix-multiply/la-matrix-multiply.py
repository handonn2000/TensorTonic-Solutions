import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    m, n = len(A), len(B[0])
    A = np.asarray(A)
    B = np.asarray(B).transpose()
    
    res = np.zeros((m, n), dtype=float)
    for i in range(m):
        for j in range(n):
            res[i][j] = np.dot(A[i], B[j])

    return res