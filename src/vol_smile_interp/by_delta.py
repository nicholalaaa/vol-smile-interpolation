import numpy as np
from .linear import linear_interp
from .neville import neville_vectorized
from .cubic_spline import CubicSpline1D


class SmileByDelta:
    """Interpolate implied volatility as a function of delta: sigma(Delta)."""
    def __init__(self, delta_nodes, vol_nodes, method="linear", spline_bc="natural"):
        d = np.asarray(delta_nodes, float)
        v = np.asarray(vol_nodes, float)
        if np.any(np.diff(d) <= 0):
            raise ValueError("delta_nodes must be strictly increasing")
        self.delta = d
        self.vol = v
        self.method = method.lower()
        if self.method == "spline":
            self.spline = CubicSpline1D(d, v, bc_type=spline_bc)
        else:
            self.spline = None

    def __call__(self, delta_eval):
        de = np.asarray(delta_eval, float)
        if self.method == "linear":
            return linear_interp(self.delta, self.vol, de)
        elif self.method == "neville":
            return neville_vectorized(self.delta, self.vol, de)
        elif self.method == "spline":
            return self.spline(de)
        else:
            raise ValueError("method must be one of: linear, neville, spline")
