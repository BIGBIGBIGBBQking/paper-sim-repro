# Skill 成长与演进日志（`evolution_log.md`）

每次完成新论文复现或新器件 DOE 后，按时间顺序追加一条精简记录，追踪本 Skill 的知识成长轨迹。

---

## v1.3.0 — 2026-12-28（防重复建模规范、高区分度配色与跨版本交付避坑）
- **单拓扑单模型原则（`references/workspace_naming_convention.md`、`solver_pitfalls.md`）**：明确 COMSOL / HFSS / Lumerical 同一拓扑仅保留 1 个实际求解长度的参数化主模型，禁止按扫参变量或中间长度克隆 `.mph / .aedt / .lms` 副本，报告目录仅留终稿与 1 份备份。
- **HFSS 高区分度可视化与短段反射判读**：新增 5 层材料高对比度配色与高透明外罩（`CLAD_SiO2` 78%、`AirBox` 92%）规范，以及 `200 µm` 显式 50 Ω 驻波反射形态与 `< −33 dB` 两口微小分离的物理判读。
- **COMSOL 6.4 实战补全**：新增 6.4 → 6.2 跨版本交付方案（发独立 `.m` 重建脚本或导出 `Complete Report`）、刻蚀扫描“联动减薄 vs 固定平板”几何口径核对、以及二维样条选点后的强制单点实跑验证。
- **Lumerical 收口校验**：明确多子图参数列表需与论文正文 1:1 严格对齐（如弯曲模场 `R = −50 / −100 / ∞ / +100 / +50 µm`）并清理中间 `.lms` 副本。

## v1.2.0 — 2026-12-07（TFLN 光调制器垂直领域架构 + `scripts/` 解耦）
- **垂直分组**：`domains/` 按薄膜铌酸锂调制器 4 大主线拆分为 `tfln_modulators/`、`tfln_twe/`、`tfln_passive/`、`tfln_testing/`，将首个实证卡片归入 `domains/tfln_modulators/tfln_mzm.md`。
- **代码与模板解耦**：新建 `scripts/` 存放可执行工具（`pub_style.py`、`polish_docx.py`），并新增 `scripts/init_project.py` 一键生成标准 8 目录复现工程；`templates/` 仅保留纯文档/CSV 模板。
- **规范化**：成长日志升级为根目录 `CHANGELOG.md`，并在 `SKILL.md` 中强制写入 8 目录文件树规则。

## v1.1.0 — 2026-12-07（支持自我成长架构 + 首个 TFLN MZM 领域卡片）
- **新增**：`domains/` 领域知识库（含 `_index.md`、`_template.md` 与首个实证卡片 `tfln_mzm.md`）。
- **新增**：`SKILL.md` 中加入 **Stage 7（Self-Evolution Protocol）**，每次任务收口时自动引导沉淀新避坑、新排查模式与新器件卡片，并支持一键同步 GitHub。
- **沉淀**：基于薄膜铌酸锂 MZM 第 3 章复现（COMSOL 6.4 + HFSS 2026 R1 + Lumerical MODE 2026 R1，C1–C19 闭环）初始化三大软件避坑库与 5 层偏差审计清单。

## v1.0.0 — 2026-12-07（初始发布）
- 建立 7 阶段强制门禁复现工作流、通用出版级绘图模块 `pub_style.py` 与无损 OOXML Word 美化脚本 `polish_docx.py`。
