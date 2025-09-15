import numpy as np

def is_dominated(point, others):
    if np.isnan(point[0]) or np.isnan(point[1]) or np.isnan(point[2]) :
        return True
    for other in others:
        # Control if all conditions are satisfied
        if (other[0] <= point[0] and other[1] <= point[1] and other[2] < point[2]) or \
            (other[0] <= point[0] and other[1] < point[1] and other[2] <= point[2]) or \
            (other[0] < point[0] and other[1] <= point[1] and other[2] <= point[2]):
            return True
    return False

def is_dominated_2d(point, others, index1, index2):
    if np.isnan(point[0]) or np.isnan(point[1]) :
        return True
    for other in others:
        # Check if all dominance conditions are met using the specified indices
        if (other[index1] <= point[index1] and other[index2] < point[index2]) or \
            (other[index1] < point[index1] and other[index2] <= point[index2]):
            return True
    return False