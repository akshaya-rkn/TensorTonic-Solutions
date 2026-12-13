import numpy as np

def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as X.
    """
    # Write code here
    x=np.array(X,dtype=float,copy=True)
    if x.ndim==1:
        x=x.reshape(-1,1)
    if strategy not in ["mean","median"]:
        raise ValueError("Invalid Type")
    for j in range(x.shape[1]):
        observed=x[~np.isnan(x[:, j]), j]
        if len(observed)==0:
            fill_val=0.0
        elif strategy=="mean":
            fill_val=np.mean(observed)
        elif strategy=="median":
            fill_val=np.median(observed)
        x[np.isnan(x[:,j]),j]=fill_val
    return x.flatten() if np.asarray(X).ndim==1 else x