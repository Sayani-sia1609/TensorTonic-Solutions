import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # Write code here
    d=0
    for a,b in zip(x,y):
       d+=abs(a-b)
    return d