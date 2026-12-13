import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """
    # Write code here
    X=np.array(X,dtype=float)
    n=X.shape[0]
    Xc=X-np.mean(X,axis=0)
    C=(Xc.T@Xc)/(n-1)
    eigen_value,eigen_vector=np.linalg.eigh(C)
    idx=np.argsort(eigen_value)[::-1]
    eigen_vector=eigen_vector[:,idx]
    W=eigen_vector[:,:k]
    X_proj=Xc@W
    return X_proj.tolist()
    