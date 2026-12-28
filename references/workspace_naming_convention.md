# 标准仿真复现目录与文件命名规范（Workspace Naming Convention）

> 每次启动新的论文复现或器件实验设计（DOE）项目时，按本规范一键初始化目录，彻底杜绝“文件散落根目录、中文路径导致 LiveLink/PyAEDT 报错、找不到旧数据、C 盘爆满”四类顽疾。

---

## 一、磁盘分区与顶级路径（纯 ASCII）

| 用途 | 推荐路径 | 规则 |
|---|---|---|
| **项目主目录** | `D:\sim_projects\<YYYY>_<device_slug>\` | 全英文小写 + 下划线（如 `2026_tfln_mzm`、`2026_si_mrr`、`2026_gc_o_band`） |
| **临时求解目录** | `D:\Temp\sim_<device_slug>\` | 存放 `.mph / .aedtresults / .lms` 等大型二进制求解缓存，项目收口后可整目录清理 |
| **Skill 实体库** | `D:\skills\paper-sim-repro\` | C 盘 `~/.agents/skills/` 仅放零占用 Junction 联接 |

---

## 二、单项目标准 8 目录骨架（数字前缀固定排序）

```text
D:\sim_projects\2026_<device_slug>\
├── 00_meta/                # 项目总控：checkpoints.csv、parameter_matrix.csv、handoff.md
├── 01_refs/                # 参考资料：原论文 PDF、PDK 手册、原图截图、paper_fig*.csv
├── 02_sim_comsol/          # 模块 A（按软件或章节分）
│   ├── scripts/            #   geom_*.m, solve_*.m, sweep_*.m, export_*.m
│   ├── data/               #   原始求解输出 CSV（只读真源）
│   └── native_plots/       #   COMSOL 原生 Image2D 图窗
├── 03_sim_hfss/            # 模块 B（结构同上：scripts/ + data/ + native_plots/）
├── 04_sim_lumerical/       # 模块 C（结构同上：scripts/ + data/ + native_plots/）
├── 05_figs_pub/            # 统一出版级出图：pub_style.py + plot_*.py + fig*.png/.pdf
├── 06_reports/             # 分节报告 .md + 合并总报告.md + 最终 Word (.docx)
└── 99_archive/             # 旧草稿、废弃试验与历史日志（留后悔药，不污染主线）
```

> **一键建目录命令（Windows PowerShell）**：
> ```powershell
> $p = "D:\sim_projects\2026_<device_slug>"
> @("00_meta","01_refs","02_sim_comsol\scripts","02_sim_comsol\data","02_sim_comsol\native_plots",
>   "03_sim_hfss\scripts","03_sim_hfss\data","03_sim_hfss\native_plots",
>   "04_sim_lumerical\scripts","04_sim_lumerical\data","04_sim_lumerical\native_plots",
>   "05_figs_pub","06_reports","99_archive") | ForEach-Object { New-Item -ItemType Directory -Force "$p\$_" | Out-Null }
> ```

---

## 三、文件命名 5 条铁律

1. **纯 ASCII + `snake_case`**：所有脚本、数据、图片均使用小写英文、数字与下划线，避免 COMSOL/MATLAB/HFSS/Lumerical 出现编码异常；仅 `06_reports/` 中的最终交付 Word 报告可使用中文文件名。
2. **图号两位数补零**：按 `fig<章>_<两位图号><子图>_<简短物理含义>.png` 命名（如 `fig3_03b_gap_E.png`、`fig3_10_wgap.png`），确保资源管理器排序与论文图序 100% 一致。
3. **脚本按动词前缀分类**：
   - `geom_*.py/.m` — 唯一几何真源与求解前预览
   - `solve_*.py/.m` — 单点设计基准与交叉验证
   - `sweep_*.py/.m` — 参数扫描与制造容差（只吐 CSV）
   - `export_*.py/.m` — 商业软件原生图窗批量导出
   - `plot_*.py` — 读取 CSV 生成统一出版级成品图（完全解耦求解）
4. **数据 CSV 见名知口径**：`<动作>_<变量>_<关键口径>.csv`（如 `sweep_wgap_h450.csv`、`paper_fig3_10.csv`、`design_point_conformal0p8.csv`）。
5. **根目录零散落**：项目根目录严禁堆放临时 PNG、`.log`、调试脚本或旧版 `.docx`；任何废弃尝试立即移入 `99_archive/`。
6. **禁止重复建模（单拓扑单模型原则）**：每个仿真软件（COMSOL / HFSS / Lumerical）中，同一拓扑结构只保留 **1 个实际求解口径的参数化主模型**，扫参仅输出 CSV 与图件，严禁每扫一个变量或中间长度就另存一份 `.mph / .aedt / .lms` 克隆体；报告目录 `06_reports/` 与 `section_docs/` 仅保留最终定稿及 1 份原始备份，及时清理中间草稿。
