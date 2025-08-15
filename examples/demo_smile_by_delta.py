import numpy as np
import matplotlib.pyplot as plt
from vol_smile_interp.by_delta import SmileByDelta


def synthetic_vol(delta):
    delta = np.asarray(delta, float)
    return 0.14 + 0.06*(2*delta-1.0)**2


def main():
    rng = np.random.default_rng(0)
    delta_nodes = np.array([0.1, 0.25, 0.5, 0.75, 0.9])
    vol_nodes = synthetic_vol(delta_nodes) + rng.normal(0, 0.001, size=delta_nodes.size)

    grid = np.linspace(0.1, 0.9, 200)

    lin = SmileByDelta(delta_nodes, vol_nodes, method="linear")
    nev = SmileByDelta(delta_nodes, vol_nodes, method="neville")
    spl = SmileByDelta(delta_nodes, vol_nodes, method="spline", spline_bc="natural")

    y_lin = lin(grid)
    y_nev = nev(grid)
    y_spl = spl(grid)
    y_true = synthetic_vol(grid)

    plt.figure(figsize=(8, 5))
    plt.plot(grid, y_true, label="True (synthetic)", linewidth=2, alpha=0.8)
    plt.plot(grid, y_lin, label="Linear")
    plt.plot(grid, y_nev, label="Neville (poly)")
    plt.plot(grid, y_spl, label="Cubic spline (natural)")
    plt.scatter(delta_nodes, vol_nodes, c="k", s=35, zorder=3, label="Nodes")
    plt.xlabel("Delta (call)")
    plt.ylabel("Implied Volatility")
    plt.title("Smile interpolation by delta: Linear vs Neville vs Cubic spline")
    plt.legend()
    plt.tight_layout()
    plt.show()

    def rmse(a, b): return float(np.sqrt(np.mean((a-b)**2)))
    print("RMSE vs synthetic curve:")
    print(f"  Linear : {rmse(y_lin, y_true):.6f}")
    print(f"  Neville: {rmse(y_nev, y_true):.6f}")
    print(f"  Spline : {rmse(y_spl, y_true):.6f}")


if __name__ == "__main__":
    main()
