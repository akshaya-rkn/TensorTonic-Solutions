
import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    A = np.array(A, dtype=float)
    n = len(A)

    # Create augmented matrix [A | I]
    I = np.eye(n)
    aug = np.hstack((A, I))

    for col in range(n):

        # Find row with largest absolute pivot
        pivot = col + np.argmax(np.abs(aug[col:, col]))

        # Check for zero pivot
        if abs(aug[pivot, col]) < 1e-12:
            return None

        # Swap rows
        aug[[col, pivot]] = aug[[pivot, col]]

        # Make pivot element 1
        aug[col] = aug[col] / aug[col, col]

        # Eliminate other entries in this column
        for row in range(n):
            if row != col:
                factor = aug[row, col]
                aug[row] = aug[row] - factor * aug[col]

    # Return right half
    return aug[:, n:]
