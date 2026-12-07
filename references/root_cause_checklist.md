# 5-Layer Root-Cause Audit Checklist

When a reproduced metric deviates beyond its tolerance in `checkpoints.csv`, **do not blindly tune parameters to match the paper**. Audit strictly in this order:

## Layer 1: Sampling & Integration Conventions
- Check probe coordinates (does a fixed `y` cross a material boundary during a geometry sweep?).
- Verify complex field magnitudes (`abs(E)^2` vs `E.^2`) and normalization denominators.
- Replace manual grid masks with solver-native domain/surface integrals (`IntSurface`, `Mode Expansion`).

## Layer 2: Boundaries, Ports & Domain Truncation
- Check substrate thickness and bottom boundary (`PEC` vs `Radiation` vs realistic `450 µm` Si).
- Check wave-port dimensions (`z_port_top`, width) and renormalization mode (`Do Not Renormalize` vs `50 Ω`).
- Verify outer domain width `W` leaves sufficient margin outside electrodes/waveguides at the widest sweep point.

## Layer 3: Material Tensors & Dispersion
- Verify anisotropic crystal axes match the simulation coordinate frame (`x/y/z` alignment).
- Check permittivity/conductivity ranges (e.g. Au $\sigma \in [4.1, 5.8]\times 10^7\ \mathrm{S/m}$, $\mathrm{SiO}_2$ $\varepsilon_r$, clamped vs unclamped LN $\varepsilon$).
- Confirm COMSOL `ChargeConservation` or solver material overrides are active.

## Layer 4: Coupled Geometry Parameterization
- Check whether sweeping one parameter physically couples to another (e.g. on a fixed `0.6 µm` wafer, increasing `etch` must thin `t_slab = t_LN - etch` and move electrodes seated on the slab).
- Run a controlled ablation (e.g. holding `t_slab` fixed vs coupled) to isolate whether the discrepancy stems from a paper simplification.

## Layer 5: Paper Internal Self-Consistency
- Cross-check paper text vs digitized figures (e.g. text $V_\pi L = 3.6$ vs contour plot `~4.0`).
- Apply closed-form physical bounds (e.g. quarter-wave reflection $|S_{11}|_{\max} \approx 2|(Z_0 - 50)/(Z_0 + 50)|$).
- Document confirmed paper inconsistencies transparently in `checkpoints.csv` and the final report instead of faking a match.
