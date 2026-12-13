import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    # Write code here
    data=np.array(x)
    N=len(data)
    rng=np.random.default_rng(seed)
    samples=rng.choice(data,size=(n_bootstrap,N),replace=True)
    means=np.mean(samples,axis=1)
    boot_mean=np.mean(means)
    alpha=(1-ci)/2
    lower=np.quantile(means,alpha)
    upper=np.quantile(means,1-alpha)
    return {"bootstrap_mean":boot_mean,"lower":lower,"upper":upper}