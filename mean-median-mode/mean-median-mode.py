from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    mean=float(np.mean(x))
    median=float(np.median(x))
    freq=Counter(x)
    max_freq=max(freq.values())
    mode=float(min([key for key,value in freq.items() if value==max_freq]))
    return {"mean":mean,"median":median,"mode":mode}