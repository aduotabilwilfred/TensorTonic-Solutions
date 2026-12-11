import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    X = np.array(x)
    Y = np.array(y)
    sum = np.dot(X,Y)
            
    return float(sum)