import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    X = np.array(x)
    Y = np.array(y)
    sum = 0.0
    for i in range(len(X)):
        sum += X[i]*Y[i]
            
    return sum