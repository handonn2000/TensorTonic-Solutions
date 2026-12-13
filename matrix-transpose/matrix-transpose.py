import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    n, m = len(A), len(A[0])
    AT = [([0]*n) for i in range(m)]

    for i in range(m):
        for j in range(n):
            AT[i][j] = A[j][i]
        
    return np.array(AT)
    