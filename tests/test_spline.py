import numpy as np
from vol_smile_interp.cubic_spline import CubicSpline1D


def test_spline_hits_nodes():
    x = np.array([0.1, 0.3, 0.6, 0.9])
    y = np.array([0.20, 0.18, 0.16, 0.19])
    spl = CubicSpline1D(x, y, bc_type="natural")
    y_at_nodes = spl(x)
    assert np.max(np.abs(y_at_nodes - y)) < 1e-12
