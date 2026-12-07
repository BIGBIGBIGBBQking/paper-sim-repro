# -*- coding: utf-8 -*-
r"""One-click initializer for a standard 8-folder simulation reproduction project.

Usage:
    python init_project.py D:\sim_projects\2026_cl_twe
"""
import shutil
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
SUBDIRS = [
    "00_meta",
    "01_refs/paper_figs",
    "02_sim_comsol/scripts", "02_sim_comsol/data", "02_sim_comsol/native_plots",
    "03_sim_hfss/scripts", "03_sim_hfss/data", "03_sim_hfss/native_plots",
    "04_sim_lumerical/scripts", "04_sim_lumerical/data", "04_sim_lumerical/native_plots",
    "05_figs_pub",
    "06_reports/section_docs",
    "99_archive",
]


def main():
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python init_project.py <target_project_dir>")
    root = Path(sys.argv[1]).resolve()
    for sub in SUBDIRS:
        (root / sub).mkdir(parents=True, exist_ok=True)
    for src_name, dst_rel in [
        ("templates/checkpoints_template.csv", "00_meta/checkpoints.csv"),
        ("templates/handoff_template.md", "00_meta/handoff.md"),
        ("scripts/pub_style.py", "05_figs_pub/pub_style.py"),
    ]:
        dst = root / dst_rel
        if not dst.exists():
            shutil.copy2(SKILL_ROOT / src_name, dst)
    print(f"Initialized standard 8-folder project at: {root}")


if __name__ == "__main__":
    main()
