import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    
    return np.linalg.norm(x-y, ord=1)