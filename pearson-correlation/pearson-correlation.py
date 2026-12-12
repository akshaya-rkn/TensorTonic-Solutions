import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here
    X=np.array(X)
    mean=np.mean(X,axis=0)
    Xc=X-mean
    std=np.std(Xc,axis=0,ddof=1)
    cov=np.dot(Xc.T,Xc)/(X.shape[0]-1)
    denominator=np.outer(std,std)
    return cov/denominator