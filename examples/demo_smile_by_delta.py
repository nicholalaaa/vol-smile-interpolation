import numpy as np
import matplotlib.pyplot as plt
from vol_smile_interp.by_delta import SmileByDelta


def synthetic_vol(delta):
    delta = np.asarray(delta, float)
    return 0.14 + 0.06*(2*delta-1.0)**2


def main():
    delta_nodes_pct = [86.03543, 81.03543, 76.03543, 61.0354, 50.0, 25.0, 10.0, 5.0, 0.0]
    vol_nodes_pct = [20.14, 18.64, 17.14, 15.64, 14.28, 15.04, 15.74, 16.44, 17.14]
    target_delta_pct = 45.0

    delta_nodes = np.array(delta_nodes_pct, dtype=float) / 100.0
    vol_nodes = np.array(vol_nodes_pct, dtype=float)
    target = float(target_delta_pct) / 100.0

    idx = np.argsort(delta_nodes)
    delta_nodes = delta_nodes[idx]
    vol_nodes = vol_nodes[idx]

    lin = SmileByDelta(delta_nodes, vol_nodes, method="linear")
    nev = SmileByDelta(delta_nodes, vol_nodes, method="neville")
    spl = SmileByDelta(delta_nodes, vol_nodes, method="spline", spline_bc="natural")

    v_lin = float(lin(target))
    v_nev = float(nev(target))
    v_spl = float(spl(target))

    print("Input nodes (delta%, vol%):")
    for d, v in zip(delta_nodes*100, vol_nodes):
        print(f"  {d:6.2f} , {v:6.2f}")

    print(f"\nTarget delta: {target_delta_pct:.2f}%")
    print("Interpolated volatilities (percent):")
    print(f"  Linear : {v_lin:.4f}%")
    print(f"  Neville: {v_nev:.4f}%")
    print(f"  Spline : {v_spl:.4f}%")

    # Plot
    grid = np.linspace(delta_nodes.min(), delta_nodes.max(), 400)
    plt.figure(figsize=(8,5))
    plt.scatter(delta_nodes*100, vol_nodes, c='k', s=35, label='HW nodes')
    plt.plot(grid*100, lin(grid),   label='Linear')
    plt.plot(grid*100, nev(grid),   label='Neville')
    plt.plot(grid*100, spl(grid),   label='Cubic spline (natural)')
    plt.axvline(target_delta_pct, color='gray', linestyle='--', linewidth=1)
    plt.scatter([target_delta_pct], [v_spl], c='tab:red', s=40, zorder=3, label='Target (spline)')
    plt.xlabel('Delta (%)')
    plt.ylabel('Implied Volatility (%)')
    plt.title('Smile interpolation by delta with HW nodes')
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
