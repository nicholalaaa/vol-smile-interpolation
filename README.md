# vol-smile-interpolation

FX volatility **smile interpolation by delta** with three methods:
- Linear
- Neville's polynomial interpolation
- Cubic spline (natural/clamped)

This repo includes a small **Python replication** of the algorithms and a place to add your **Excel/VBA** workbook and exported modules for reviewers.

---

## Install
```bash
pip install -r requirements.txt
```

## Quick start (Python demo)
```bash
# from repo root
export PYTHONPATH=$PWD/src      # Windows PowerShell: $env:PYTHONPATH="$PWD/src"
python -m examples.demo_smile_by_delta
```
This plots Linear vs Neville vs Cubic-spline interpolation on a toy smile.

---

## Use your homework nodes (delta/vol in %)
You can reproduce the exact table from your HW (delta, vol in percent) and evaluate a target delta.

Create `examples/demo_hw_nodes.py` with:
```python
import numpy as np
import matplotlib.pyplot as plt
from vol_smile_interp.by_delta import SmileByDelta

# paste your nodes (percent)
delta_pct = [86.03543, 81.03543, 76.03543, 61.0354, 50.0, 25.0, 10.0, 5.0, 0.0]
vol_pct = [20.14, 18.64, 17.14, 15.64, 14.28, 15.04, 15.74, 16.44, 17.14]
target_pct = 45.0

# convert to [0,1] and sort ascending (required)
d = np.sort(np.array(delta_pct)/100.0)
v = np.array(vol_pct)[np.argsort(np.array(delta_pct))]

lin = SmileByDelta(d, v, method="linear")
nev = SmileByDelta(d, v, method="neville")
spl = SmileByDelta(d, v, method="spline")

x = target_pct/100.0
print("Target @ 45% delta:")
print(f"  Linear : {float(lin(x)):.4f}%")
print(f"  Neville: {float(nev(x)):.4f}%")
print(f"  Spline : {float(spl(x)):.4f}%")

# plot
grid = np.linspace(d.min(), d.max(), 400)
import matplotlib.pyplot as plt
plt.figure(figsize=(8,5))
plt.scatter(d*100, v, c='k', s=35, label='HW nodes')
plt.plot(grid*100, lin(grid), label='Linear')
plt.plot(grid*100, nev(grid), label='Neville')
plt.plot(grid*100, spl(grid), label='Cubic spline')
plt.axvline(target_pct, color='gray', linestyle='--', linewidth=1)
plt.xlabel('Delta (%)'); plt.ylabel('Implied Vol (%)')
plt.title('Smile interpolation by delta (homework nodes)')
plt.legend(); plt.tight_layout(); plt.show()
```

Run it:
```bash
export PYTHONPATH=$PWD/src
python -m examples.demo_hw_nodes
```

---

## API (Python)
```python
from vol_smile_interp.by_delta import SmileByDelta
smile = SmileByDelta(delta_nodes, vol_nodes, method="spline")  # or "linear", "neville"
vols = smile(delta_eval_grid)  # vectorized
```
- `delta_nodes`: strictly increasing in [0,1] (choose call or put delta and be consistent).
- `vol_nodes`: same shape as `delta_nodes`, in % or decimals (just be consistent).
- `delta_eval_grid`: scalars or arrays; returns vols at those deltas.

---

## Tests
```bash
export PYTHONPATH=$PWD/src
pytest -q
```
- `test_neville.py`: exactness on cubic polynomial samples.
- `test_spline.py`: spline passes through nodes.

---

## Notes & tips
- **By-delta** interpolation tends to be smoother for FX than raw strike spacing.
- Neville is stable for evaluation but can oscillate between far-apart nodes; a cubic spline (natural or clamped) is usually smoother.
- Extrapolation beyond the smallest/largest node is not constrained; clamp or extrapolate with care.
