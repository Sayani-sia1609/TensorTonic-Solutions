import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    arr=[]
    
    for i in range(len(A[0])):
        row=[]
        for j in range(len(A)):
            row.append(A[j][i])

        arr.append(row)

    return arr