import numpy as np
import math

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """

    L1 = sum(abs(i) for i in v)
    L2 = math.sqrt(sum(i**2 for i in v))
    inf = max(abs(i) for i in v)
    
    return [L1, L2, inf]