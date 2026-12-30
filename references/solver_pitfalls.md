# Commercial Solver Pitfalls Reference

Battle-tested fixes verified on Windows with COMSOL 6.4, ANSYS HFSS 2026 R1 (PyAEDT), and ANSYS Lumerical MODE 2026 R1.

## 1. COMSOL Multiphysics 6.x (MATLAB LiveLink)

- **Free Space Overriding Materials (`Electrostatics`)**: COMSOL 6.4 creates a default `Free Space (fsp1)` domain feature that forces `eps_r = 1` on all domains. Always add an explicit `ChargeConservation` domain feature on all dielectric domains so anisotropic/custom permittivities take effect.
- **Dynamic Dataset Detection**: In multiphysics models (`es` + `ewfd`), never hardcode `'dset1'` vs `'dset2'`. Inspect `model.result.dataset(tag).getString('solution')` to map `'sol1'` and `'sol2'` dynamically.
- **Native `Image2D` Export**: Use `img.set('size', 'manualweb')` (not `'manual'`), attach a dedicated zoomed `view2d` (`zoomextents = 'off'`), and enable `legend`, `title`, `axes`, `grid`.
- **Native Integration Over Grid Masking**: For multiphysics overlaps (e.g. electro-optic $\Gamma$), use COMSOL native `IntSurface` with `withsol('sol1', ...)` on named material selections instead of manual MATLAB grid masks.
- **Server Hygiene & ASCII Paths**: Run active `.m` / `.mph` files under an ASCII directory (e.g. `D:\Temp\...`) and wrap LiveLink calls in `try/catch` to `taskkill` any self-started `comsolmphserver` PID.
- **Cross-Version Handoff (6.4 → 6.2)**: `.mph` files are not backward-compatible. Always share the standalone MATLAB build script (`.m`) so older COMSOL versions rebuild natively in ~20 s, or export `Results → Reports → Complete Report (.docx/.html)` for version-independent auditing.
- **Coupled Wafer Thinning vs. Fixed Slab**: When sweeping ridge `etch` on a fixed-thickness wafer (`slab = t_total - etch`), electrodes drop with the slab and E-field decays steeper (~43%) than holding `slab` and electrode height fixed (~29%). Always state which geometry convention is used when benchmarking against literature.
- **Mandatory Live Verification of 2D-Spline Optima**: After finding a contour optimum via 2D spline interpolation on a coarse sweep grid (e.g. 50 points), round to clean fabrication numbers and run a live COMSOL single-point solve to verify spline prediction error (`< 1%`).

## 2. ANSYS HFSS / PyAEDT 2026 R1

- **Thin Substrate Microstrip Trap**: Truncating a thick Si substrate (`450 µm`) to `20 µm` with a bottom PEC turns a CPW into a ~28 Ω microstrip. Always use realistic substrate thickness (`450 µm`) and fix wave-port height (`z_port_top ≈ 90–120 µm`).
- **Dual Port Normalization**:
  - Extract intrinsic transmission-line parameters (`Z0`, `n_p = sqrt(eps_eff)`, `alpha`) with wave ports set to `Do Not Renormalize`.
  - Evaluate 50 Ω system S-parameters (`S11`, `S21`) with explicit `50 Ω` renormalization.
- **Anisotropic Tensor Rotation**: When propagation changes axis (e.g. along `+X` for I/O bends), transpose the permittivity tensor accordingly (`LN_xcut = [44.3, 27.9, 44.3]`).
- **Radiation Boundary Scope**: Assign `Radiation` only to non-port outer faces of the `AIR` box; never overwrite wave-port faces.
- **PyAEDT 2026 R1 Sweep Stability**: Call `odesign.Analyze("Setup1 : Sweep1")` directly; avoid leaving `Gamma(Port1)` expressions that can stall post-processing.
- **Single-Model Discipline (No Duplicate `.aedt` Clones)**: Keep **1** parametric `.aedt` per distinct topology at the actual solvable length (e.g. `200 µm` straight section + `1` I/O transition model). Sweep parameters in memory and export CSVs — never save cloned `.aedt` files per sweep variable.
- **High-Contrast Layer Coloring & Transparent Enclosures**: Assign distinct colors to each material and high transparency to outer shells (`Au` bright gold `0%`, `LN` magenta `0%`, `BOX` sky blue `25%`, `CLAD_SiO2` mint `78%`, `Si` dark slate `0%`, `AirBox` pale gray `92%`) so internal structures are immediately distinguishable upon opening HFSS.
- **Mandatory In-Software Native Plotting & Image Export**: Every HFSS simulation MUST create native AEDT reports (`Results → Create Modal Solution Data Report` via PyAEDT `post.create_report(...)` for `dB(S(1,1))`, `dB(S(2,1))`, `re(Zo(Port1))`, `re(Epsilon(Port1))`, etc.) and native Field Overlays (`Mag_E` on wave ports / cross-sections), keep them mounted inside the `.aedt` tree for GUI inspection, and **export images directly from HFSS** (`post.export_report_to_file` / `ExportImageToFile` / `post.export_model_picture`). Never skip HFSS native plotting or rely solely on external Python CSV plots.
- **Short-Segment 50 Ω Reflection Shape**: Uniform-line reflection obeys $|S_{11}(f)| \propto |\sin(2\pi f n_p L / c)|$. A `200 µm` solve pushes the first quarter-wave peak to `~165 GHz` (appearing monotonic over 1–60 GHz vs `1000 µm` peaking near `33 GHz`). Below `−33 dB`, tiny `S11/S22` separation from unstructured tetrahedral mesh asymmetry is normal.

## 3. ANSYS Lumerical MODE 2026 R1 (FDE + varFDTD)

- **Pure Fundamental-Mode Tolerance (`Mode Expansion`)**: For MMI fabrication-tolerance sweeps, never rely solely on raw power monitors (higher-order modes pollute curves). Attach `Mode Expansion` monitors and extract `T_forward` for the fundamental TE0 mode.
- **Bent Waveguide Offset Calibration**: Use native `bent waveguide` FDE solver with PML boundaries to extract mode-centroid shift `x_c` and optimal straight-to-bend / bend-to-bend lateral offsets (`offset1/2/3`).
- **Conformal 3D Extrusion**: Centralize conformal sidewall/cladding geometry in one shared module (`lum_geom.py`) and export refractive-index mesh slices before running sweeps.
- **Single-Model Hygiene & Panel-to-Paper Alignment**: Retain only final settled `.lms` models (purge `_tmp_*`, non-final length/radius sweep copies, and unsolved `verify_*.lms` shells). Before finalizing multi-panel mode plots (e.g. bend radius comparison), verify that the plotted parameter list matches the thesis text 1:1 (e.g. `R = −50, −100, ∞, +100, +50 µm`).
