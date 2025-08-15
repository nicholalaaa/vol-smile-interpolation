import numpy as np


def neville(x_nodes, y_nodes, x_eval):
    """Neville's algorithm to evaluate the interpolating polynomial at x_eval."""
    x = np.asarray(x_nodes, float)
    y = np.asarray(y_nodes, float)
    if np.any(np.diff(x) == 0):
        raise ValueError("x_nodes must be distinct.")
    x0 = float(x_eval)
    n = len(x)
    q = y.astype(float).copy()
    for m in range(1, n):
        for i in range(n - m):
            q[i] = ((x0 - x[i+m]) * q[i] + (x[i] - x0) * q[i+1]) / (x[i] - x[i+m])
    return float(q[0])


def neville_vectorized(x_nodes, y_nodes, x_eval_array):
    x_eval_array = np.atleast_1d(x_eval_array).astype(float)
    return np.array([neville(x_nodes, y_nodes, xv) for xv in x_eval_array], dtype=float)
