import numpy as np


def linear_interp(x_nodes, y_nodes, x_eval):
    """Piecewise linear interpolation. x_nodes must be strictly increasing."""
    x = np.asarray(x_nodes, dtype=float)
    y = np.asarray(y_nodes, dtype=float)
    xe = np.asarray(x_eval, dtype=float)
    if np.any(np.diff(x) <= 0):
        raise ValueError("x_nodes must be strictly increasing.")
    return np.interp(xe, x, y)
