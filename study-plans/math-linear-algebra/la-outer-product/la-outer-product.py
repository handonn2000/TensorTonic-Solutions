import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    m, n = len(u), len(v)
    u = np.asarray(u)
    v = np.asarray(v)

    M = np.zeros((m, n), dtype=float)
    for i in range(m):
        M[i] = u[i] * v

    return M