import numpy as np

def batch_generator(X: list, y: list, batch_size: int, seed: int = 42, drop_last: bool = False):
    """
    Returns a generator of (X_batch, y_batch) tuples.
    """
    # Write code here
    X=np.array(X)
    y=np.array(y)
    n=len(X)
    rng=np.random.default_rng(seed)
    indices=rng.permutation(n)
    X=X[indices]
    y=y[indices]
    for start in range(0,n,batch_size):
        end=start+batch_size
        X_batch=X[start:end]
        y_batch=y[start:end]
        if drop_last and len(X_batch)<batch_size:
            break
        yield X_batch,y_batch