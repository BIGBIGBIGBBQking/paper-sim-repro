# Commercial Solver Pitfalls Reference

Battle-tested fixes verified on Windows with COMSOL 6.4, ANSYS HFSS 2026 R1 (PyAEDT), and ANSYS Lumerical MODE 2026 R1.

## 1. COMSOL Multiphysics 6.x (MATLAB LiveLink)

- **Free Space Overriding Materials (`Electrostatics`)**: COMSOL 6.4 creates a default `Free Space (fsp1)` domain feature that forces `eps_r = 1` on all domains. Always add an explicit `ChargeConservation` domain feature on all dielectric domains so anisotropic/custom permittivities take effect.
- **Dynamic Dataset Detection**: In multiphysics models (`es` + `ewfd`), never hardcode `'dset1'` vs `'dset2'`. Inspect `model.result.dataset(tag).getString('solution')` to map `'sol1'` and `'sol2'` dynamically.
- **Native `Image2D` Export**: Use `img.set('size', 'manualweb')` (not `'manual'`), attach a dedicated zoomed `view2d` (`zoomextents = 'off'`), and enable `legend`, `title`, `axes`, `grid`.
- **Native Integration Over Grid Masking**: For multiphysics overlaps (e.g. electro-optic $\Gamma$), use COMSOL native `IntSurface` with `withsol('sol1', ...)` on named material selections instead of manual MATLAB grid masks.
- **Server Hygiene & ASCII Paths**: Run active `.m` / `.mph` files under an ASCII directory (e.g. `D:\Temp\...`) and wrap LiveLink calls in `try/catch` to `taskkill` any self-started `comsolmphserver` PID.

## 2. ANSYS HFSS / PyAEDT 2026 R1

- **Thin Substrate Microstrip Trap**: Truncating a thick Si substrate (`450 µm`) to `20 µm` with a bottom PEC turns a CPW into a ~28 Ω microstrip. Always use realistic substrate thickness (`450 µm`) and fix wave-port height (`z_port_top ≈ 90–120 µm`).
- **Dual Port Normalization**:
  - Extract intrinsic transmission-line parameters (`Z0`, `n_p = sqrt(eps_eff)`, `alpha`) with wave ports set to `Do Not Renormalize`.
  - Evaluate 50 Ω system S-parameters (`S11`, `S21`) with explicit `50 Ω` renormalization.
- **Anisotropic Tensor Rotation**: When propagation changes axis (e.g. along `+X` for I/O bends), transpose the permittivity tensor accordingly (`LN_xcut = [44.3, 27.9, 44.3]`).
- **Radiation Boundary Scope**: Assign `Radiation` only to non-port outer faces of the `AIR` box; never overwrite wave-port faces.
- **PyAEDT 2026 R1 Sweep Stability**: Call `odesign.Analyze("Setup1 : Sweep1")` directly; avoid leaving `Gamma(Port1)` expressions that can stall post-processing.

## 3. ANSYS Lumerical MODE 2026 R1 (FDE + varFDTD)

- **Pure Fundamental-Mode Tolerance (`Mode Expansion`)**: For MMI fabrication-tolerance sweeps, never rely solely on raw power monitors (higher-order modes pollute curves). Attach `Mode Expansion` monitors and extract `T_forward` for the fundamental TE0 mode.
- **Bent Waveguide Offset Calibration**: Use native `bent waveguide` FDE solver with PML boundaries to extract mode-centroid shift `x_c` and optimal straight-to-bend / bend-to-bend lateral offsets (`offset1/2/3`).
- **Conformal 3D Extrusion**: Centralize conformal sidewall/cladding geometry in one shared module (`lum_geom.py`) and export refractive-index mesh slices before running sweeps.
