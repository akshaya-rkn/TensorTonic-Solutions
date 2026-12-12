import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    pmf=[]
    for value in x:
        if value==1:
            pmf.append(p)
        elif value==0:
            pmf.append(1-p)
        else:
            pmf.append(0.0)
    mean=p
    var=p*(1-p)
    return {"pmf":pmf,"mean":mean,"variance":var}
    