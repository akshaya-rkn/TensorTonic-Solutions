import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a=np.array(a)
    b=np.array(b)
    dot=np.dot(a,b)
    a_m=np.linalg.norm(a);
    b_m=np.linalg.norm(b);
    if a_m==0 or b_m==0:
        return 0.0
    return float(dot/(a_m*b_m))