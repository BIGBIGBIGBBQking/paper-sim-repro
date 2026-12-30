---
name: paper-sim-repro
description: >-
  End-to-end multiphysics simulation reproduction and DOE (Design of Experiments)
  workflow for photonics, RF/microwave, and integrated-device research papers using
  commercial solvers (COMSOL Multiphysics, ANSYS HFSS/PyAEDT, ANSYS Lumerical MODE).
  Use whenever the user wants to reproduce a paper's simulation chapters/figures,
  design structured parametric sweeps (DOE), cross-verify results across solvers,
  audit discrepancy root causes, redraw publication-grade figures (paired with
  modelviz-skill), or compile a formatted Word (.docx) reproduction report.
---

# Paper Simulation Reproduction & DOE Workflow (`paper-sim-repro`)

A gated 7-stage methodology for reproducing complex multiphysics papers and executing disciplined experimental designs (DOE) across **COMSOL 6.x**, **ANSYS HFSS (PyAEDT)**, and **ANSYS Lumerical MODE (FDE + varFDTD)**.

## Hard Non-Negotiable Rules

1. **Commercial Solvers Only**: Never replace genuine FEM/FDTD/FDE physics with ad-hoc Python toy solvers.
2. **Checkpoint-First**: Never launch sweeps before building `checkpoints.csv` (target values, paper sources, tolerances) and `paper_parameter_matrix.csv`.
3. **Mandatory Geometry Gate**: For every new geometry, export a pre-solve cross-section / top-view / refractive-index mesh preview and verify domain count, no overlaps, no gaps, and material mapping **before** running any solver.
4. **Sanity + Cross-Check Before Sweeps**: Solve a single design point first and cross-verify the hardest physical anchor (e.g. waveguide `neff`) across two independent solvers before launching multi-point sweeps.
5. **Compute / Plot Decoupling & Mandatory HFSS In-Software Figures**: Solver scripts output **raw CSV tables + native solver plot windows**. **For ANSYS HFSS specifically, every simulation MUST generate and export its figures natively inside HFSS/AEDT** (native `CreateReport` 2D rectangular/Smith plots for `S11`/`S21`/`Z0`/`eps_eff`, native Field Overlays such as port/cross-section `Mag_E`, and native 3D model views via `export_to_image` / `ExportImageToFile` — never rely solely on external Python/Matplotlib redraws without in-software HFSS native plots). Publication figures are then redrawn by separate Python scripts (`scripts/pub_style.py`, aligned with `modelviz-skill`) followed by visual QA.
6. **ASCII Solver Paths**: Keep active COMSOL/MATLAB/Lumerical/HFSS working directories under ASCII-only paths (e.g. `D:\sim_projects\<YYYY>_<device_slug>\` and `D:\Temp\sim_<device_slug>\`) and copy verified outputs back to the workspace.
7. **Standard 8-Folder Tree & Naming**: Every new project MUST be initialized with the numbered 8-folder ASCII layout (`00_meta/`, `01_refs/`, `02_sim_*/`..`04_sim_*/`, `05_figs_pub/`, `06_reports/`, `99_archive/`) and `snake_case` naming (`geom_ / solve_ / sweep_ / export_ / plot_`, zero-padded `fig3_03b_*.png`); never dump stray scripts, logs, or temp plots in the project root. See [references/workspace_naming_convention.md](./references/workspace_naming_convention.md).

## 7-Stage Execution Procedure

### Stage 0 — Workspace Init, Paper Breakdown & Checkpoints
- Initialize the standard 8-folder ASCII project tree under `D:\sim_projects\<YYYY>_<device_slug>\` via `python scripts/init_project.py <dir>` following [references/workspace_naming_convention.md](./references/workspace_naming_convention.md).
- Extract all stated/inferred parameters into `00_meta/paper_parameter_matrix.csv`.
- Initialize `00_meta/checkpoints.csv` from [templates/checkpoints_template.csv](./templates/checkpoints_template.csv).
- Digitize reference paper curves into `01_refs/paper_fig*.csv` and note any internal text-vs-figure contradictions up front.

### Stage 1 — Single Source of Truth Geometry & Pre-Solve Gate
- Centralize dimensions and material tensors so all solvers share identical physical definitions.
- Export pre-solve geometry / refractive-index mesh plots; assert domain counts and zero overlaps before solving.

### Stage 2 — Design-Point Sanity & Cross-Solver Verification
- Solve the nominal design point first.
- Cross-check the hardest anchor (e.g. fundamental mode `neff`) between two independent solvers (target agreement `< 0.05%`).

### Stage 3 — Layered DOE Sweeps & System Cascading
- Execute modular sweeps: single-parameter sensitivities → 2D trade-off contours → broadband frequency sweeps → sub-component complex S-parameter/transfer-matrix cascading.
- Always consult [references/solver_pitfalls.md](./references/solver_pitfalls.md) before writing solver automation scripts.

### Stage 4 — 5-Layer Root-Cause Audit
- For any checkpoint outside tolerance, run controlled ablations following [references/root_cause_checklist.md](./references/root_cause_checklist.md).
- Record exact code-level or physical causes rather than artificially tuning parameters.

### Stage 5 — Decoupled Publication Plotting & Visual QA
- Keep native solver renders for 2D field/mode/geometry maps. **For HFSS, verify that native in-software plots (AEDT `Results` reports + Field Overlays + 3D model views) are both saved inside the `.aedt` project tree and exported directly as PNG images from HFSS.**
- Redraw all quantitative curves/contours from raw CSVs using [scripts/pub_style.py](./scripts/pub_style.py) (unified palette, inward ticks, PCHIP smoothing + hollow markers, solid design-point marker, bottom legend).
- Visually inspect every generated figure and fix any label/legend overlap before proceeding.

### Stage 6 — Modular Archiving, Handoff & Word Report Export
- Keep each solver module strictly inside its numbered folder (`02_sim_comsol/`, `03_sim_hfss/`, `04_sim_lumerical/`, each with `scripts/`, `data/`, `native_plots/`), move deprecated drafts to `99_archive/`, and generate a root `README.md` directory tree.
- Maintain a concise one-page `00_meta/handoff.md` from [templates/handoff_template.md](./templates/handoff_template.md).
- Merge section Markdown reports into `06_reports/`, convert via `pandoc` (`--toc --from markdown+tex_math_dollars+pipe_tables`), and style tables/fonts/margins via [scripts/polish_docx.py](./scripts/polish_docx.py).

### Stage 7 — Self-Evolution Protocol (Skill Growth Loop)
Before starting a new device reproduction, check [domains/_index.md](./domains/_index.md) and load any matching domain card (`domains/<device>.md`) so past lessons apply immediately.
At the end of every completed paper reproduction or new device DOE (e.g., passive filters, micro-ring modulators, grating couplers, metasurfaces), **automatically propose and (with user confirmation) write back reusable knowledge**:
1. **New Solver Pitfall** → Append verified fix to [references/solver_pitfalls.md](./references/solver_pitfalls.md).
2. **New Discrepancy Pattern** → Append to [references/root_cause_checklist.md](./references/root_cause_checklist.md).
3. **New Device / Physics Domain** → Create `domains/<device_slug>.md` from [domains/_template.md](./domains/_template.md) and register it in [domains/_index.md](./domains/_index.md).
4. **Log & Sync** → Append a dated entry to [CHANGELOG.md](./CHANGELOG.md) and remind the user to `git commit && git push` to sync their growing GitHub skill repo.

## Included Resources

- **Detailed User Guide & Changelog**: [README.md](./README.md), [CHANGELOG.md](./CHANGELOG.md)
- **TFLN Domain Knowledge Base**: [domains/_index.md](./domains/_index.md), [domains/_template.md](./domains/_template.md), [domains/tfln_modulators/tfln_mzm.md](./domains/tfln_modulators/tfln_mzm.md)
- **References**: [references/solver_pitfalls.md](./references/solver_pitfalls.md), [references/root_cause_checklist.md](./references/root_cause_checklist.md), [references/workspace_naming_convention.md](./references/workspace_naming_convention.md)
- **Executable Scripts**: [scripts/init_project.py](./scripts/init_project.py), [scripts/pub_style.py](./scripts/pub_style.py), [scripts/polish_docx.py](./scripts/polish_docx.py)
- **Templates**: [templates/checkpoints_template.csv](./templates/checkpoints_template.csv), [templates/handoff_template.md](./templates/handoff_template.md)
