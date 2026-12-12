import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    res=[]
    n=len(A)
    m=len(A[0])
    for j in range(m):
        row=[]
        for i in range(n):
            row.append(A[i][j])
        res.append(row)
    return np.array(res)
            