import numpy as np
import math

def euclidean_distance(x: list, y: list) -> float:
    x = np.asarray(x)
    y = np.asarray(y)

    return math.sqrt(sum((x - y)**2))