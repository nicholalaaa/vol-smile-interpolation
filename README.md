# vol-smile-interpolation

FX volatility smile interpolation **by delta** with three methods:
- Linear
- Neville's polynomial interpolation
- Cubic spline (natural/clamped via tridiagonal solve)

This repo provides a small Python replication of the algorithms and a place to add your Excel/VBA workbook and exported modules for reviewers.

## What's here
- `src/vol_smile_interp/` — Python implementations for linear, Neville, and cubic-spline interpolation; Black-Scholes helpers.
- `examples/demo_smile_by_delta.py` — generates a synthetic smile on delta-nodes and compares the three methods.
- `vba/` — put your Excel workbook here (e.g., `SmileInterpolation.xlsm`) and export VBA modules into `vba/modules/`.
- `tests/` — basic unit tests (Neville exactness on polynomials; spline passes through nodes).

> Interpolation by delta means we treat delta (call or put) as the x-axis and fit IV(Delta). This avoids kinks from strike spacing and is common for FX surfaces.

## Run the Python demo
```bash
pip install -r requirements.txt
export PYTHONPATH=$PWD/src
python -m examples.demo_smile_by_delta
```

## Add your Excel/VBA
1) Copy your workbook into `vba/` (e.g., `vba/SmileInterpolation.xlsm`).
2) In the VBA Editor: right-click each module -> Export File... into `vba/modules/`
   - Suggested names: `LinearInterp.bas`, `Neville.bas`, `CubicSpline.bas`, `Tridiagonal.bas`, `UI.bas`
3) (Optional) Use git-lfs if your `.xlsm` is large:
```bash
git lfs install
git lfs track "*.xlsm"
```

## Notes
- Neville reproduces any polynomial of degree <= (n-1) through n points exactly; it is a stable way to evaluate the interpolating polynomial at an x of interest without explicitly forming coefficients.
- A cubic spline (natural/clamped) provides a smooth C1 curve and typically avoids oscillations that appear with high-degree global polynomials.
- When comparing interpolation methods, prefer delta (or moneyness) as the x-axis rather than raw strike spacing.
