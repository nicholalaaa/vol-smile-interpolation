import numpy as np
from vol_smile_interp.neville import neville


def test_neville_exact_on_cubic():
    f = lambda x: 1 + 2*x - 3*x**2 + x**3
    x_nodes = np.array([-1.0, -0.2, 0.5, 1.2])
    y_nodes = f(x_nodes)
    x_eval = 0.3
    y_eval = neville(x_nodes, y_nodes, x_eval)
    assert abs(y_eval - f(x_eval)) < 1e-12
