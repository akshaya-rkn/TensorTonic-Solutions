import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    x=np.array(x,dtype=float)
    S=0.0
    x_bar=np.mean(x);
    for x_i in x:
        S+=((x_i-x_bar)**2)
    s=np.sqrt(S/(x.shape[0]-1))
    denom=s/np.sqrt(x.shape[0])
    t=(x_bar-mu0)/denom
    t=np.where(s==0,np.inf,t)
    return float(t)