import numpy as np


class CubicSpline1D:
    """Natural or clamped cubic spline through (x_i, y_i)."""
    def __init__(self, x, y, bc_type="natural", dydx0=0.0, dydxN=0.0):
        x = np.asarray(x, float)
        y = np.asarray(y, float)
        if len(x) != len(y):
            raise ValueError("x and y must have same length")
        if np.any(np.diff(x) <= 0):
            raise ValueError("x must be strictly increasing")
        self.x, self.y = x, y
        n = len(x)
        h = np.diff(x)
        A = np.zeros((n, n))
        rhs = np.zeros(n)
        for i in range(1, n-1):
            A[i, i-1] = h[i-1]/6.0
            A[i, i] = (h[i-1] + h[i])/3.0
            A[i, i+1] = h[i]/6.0
            rhs[i] = (y[i+1]-y[i])/h[i] - (y[i]-y[i-1])/h[i-1]
        if bc_type == "natural":
            A[0, 0], A[-1, -1] = 1.0, 1.0
            rhs[0], rhs[-1] = 0.0, 0.0
        elif bc_type == "clamped":
            A[0, 0], A[-1, -1] = 1.0, 1.0
            rhs[0] = dydx0
            rhs[-1] = dydxN
        else:
            raise ValueError("bc_type must be 'natural' or 'clamped'")
        M = np.linalg.solve(A, rhs)
        self.M = M
        self.h = h

    def __call__(self, xq):
        xq = np.atleast_1d(xq).astype(float)
        yq = np.empty_like(xq)
        for k, xv in enumerate(xq):
            i = np.searchsorted(self.x, xv) - 1
            i = np.clip(i, 0, len(self.x)-2)
            h = self.h[i]
            x_i, x_ip1 = self.x[i], self.x[i+1]
            y_i, y_ip1 = self.y[i], self.y[i+1]
            M_i, M_ip1 = self.M[i], self.M[i+1]
            t = (xv - x_i)/h
            a, b = (1 - t), t
            yv = (a*y_i + b*y_ip1
                  + ((a**3 - a)*M_i + (b**3 - b)*M_ip1) * (h*h)/6.0)
            yq[k] = yv
        return yq if yq.size > 1 else float(yq[0])
