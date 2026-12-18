import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    sum=0
    n=len(y_pred)
    for x,z in zip(y_pred,y_true):
        sum+=(z-x)**2
    return sum/n