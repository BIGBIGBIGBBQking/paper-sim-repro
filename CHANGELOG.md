# Skill 成长与演进日志（`evolution_log.md`）

每次完成新论文复现或新器件 DOE 后，按时间顺序追加一条精简记录，追踪本 Skill 的知识成长轨迹。

---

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
