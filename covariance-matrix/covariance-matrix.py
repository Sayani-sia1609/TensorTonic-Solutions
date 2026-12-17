import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    X = np.array(X)

    meu = np.mean(X, axis=0)

    xc = X - meu

    xc_t = np.transpose(xc)

    cov = np.dot(xc_t, xc) / (len(X) - 1)

    return cov