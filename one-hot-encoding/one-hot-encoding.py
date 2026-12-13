import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    # Write code here
    y=np.array(y,dtype=int)
    if num_classes is None:
        num_classes=np.max(y)+1
    res=np.zeros((len(y),num_classes),dtype=float)
    res[np.arange(len(y)),y]=1.0
    return res