import numpy as np
import math

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    v = np.asarray(v)
    L1 = np.linalg.norm(v, ord=1)
    L2 = np.linalg.norm(v, ord=2)
    inf = np.linalg.norm(v, ord=np.inf)

    return [L1, L2, inf]