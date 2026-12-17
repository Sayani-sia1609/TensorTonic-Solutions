import numpy as np

def dot_product(x: list, y: list) -> float:
    sum=0
    for a,b in zip(x,y):
        sum+=a*b

    return sum