# `paper-sim-repro` — 多物理场论文仿真复现与实验设计（DOE）Skill

> **定位**：面向光电子芯片、射频微波与集成多物理场器件的**商业软件仿真复现与结构化实验设计（DOE）工作流 Skill**。  
> **实证基础**：提炼自薄膜铌酸锂（LNOI）马赫-曾德尔调制器第 3 章全链路复现实战（COMSOL Multiphysics 6.4 + ANSYS HFSS 2026 R1 / PyAEDT + ANSYS Lumerical MODE 2026 R1，19 项量化检查点闭环）。

---

## 一、为什么需要这个 Skill？

做多物理场论文复现或新器件实验设计时，最常见也最浪费时间的 5 个坑是：
1. **没建锚点就开跑**：跑完几十个点才发现论文图上读数和正文自相矛盾，或者扫错了设计点；
2. **几何没核对就求解**：域重叠、共形包层画错、张量主轴没转置，白白耗掉几小时算力；
3. **跨软件口径打架**：COMSOL、HFSS、Lumerical 各自用了一套微调过的几何或材料，最后合不成一篇逻辑自洽的报告；
4. **遇偏差就盲目凑数**：没做控制变量排查就乱改介电常数，破坏了物理真实性；
5. **计算与绘图耦合**：想改一下坐标轴字号或配色，居然要重新跑一遍 COMSOL/HFSS 仿真。

`paper-sim-repro` 通过 **6 条硬性铁律 + 7 阶段强制门禁 + 5 层偏差审计 + 解耦出图与 Word 自动排版**，把整套科研仿真工程化、可复用化。

---

## 二、目录结构

```text
~/.agents/skills/paper-sim-repro/
├── SKILL.md                             # Agent 自动发现与执行的标准指令集
├── README.md                            # 本使用手册（详细流程、DOE 指南与命令速查）
├── CHANGELOG.md                         # 版本成长与演进日志
├── LICENSE                              # MIT 开源协议
├── .gitignore                           # 忽略缓存与大型仿真工程文件
├── domains/                             # 【TFLN 光调制器垂直领域知识库】
│   ├── _index.md                        #   领域总索引（启动任务时自动检索）
│   ├── _template.md                     #   新器件卡片标准模板
│   ├── tfln_modulators/                 #   MZM / 折叠臂 / MRM / IQ / MRR
│   │   └── tfln_mzm.md                  #     首个实证卡片：薄膜铌酸锂 MZM 调制器
│   ├── tfln_twe/                        #   CL-TWE 100 GHz+ 行波电极与衬底工程
│   ├── tfln_passive/                    #   倒锥 SSC / 光栅耦合器 / MMI / PSR
│   └── tfln_testing/                    #   SITRI PDK 版图与 VNA/EO 实测反演
├── references/                          # 【方法论与避坑库】
│   ├── solver_pitfalls.md               #   COMSOL / HFSS / Lumerical 三大商业软件实战避坑库
│   ├── root_cause_checklist.md          #   5 层控制变量偏差排查清单
│   └── workspace_naming_convention.md   #   标准 8 目录骨架与文件命名 5 铁律
├── scripts/                             # 【可执行工具箱】
│   ├── init_project.py                  #   一键创建标准 8 目录新复现工程
│   ├── pub_style.py                     #   出版级统一绘图样式模块（兼容 modelviz-skill）
│   └── polish_docx.py                   #   pandoc 生成 Word 的无损 OOXML 样式美化脚本
└── templates/                           # 【纯文本/表格模板】
    ├── checkpoints_template.csv         #   量化验收检查点总表模板（C1..Cn）
    └── handoff_template.md              #   跨会话单页交接模板
```

---

## 三、安装与触发方式

### 一键安装（推荐）
将本仓库克隆到本地 Agent Skill 目录即可被 Antigravity / Claude Code / Codex 自动发现：

```bash
# macOS / Linux / Git Bash
git clone https://github.com/BIGBIGBIGBBQking/paper-sim-repro.git ~/.agents/skills/paper-sim-repro

# Windows PowerShell
git clone https://github.com/BIGBIGBIGBBQking/paper-sim-repro.git "$env:USERPROFILE\.agents\skills\paper-sim-repro"
```

### 如何在对话中触发
- **显式调用**：*“用 `paper-sim-repro` skill 帮我拆解这篇论文的第 X 章并制定复现计划”*；
- **自然语言触发**：只要你提出*“复现某篇光电子/射频论文仿真”“基于 COMSOL/HFSS/Lumerical 做参数扫描与实验设计（DOE）”“把多节仿真合并导出出版级 Word 报告”*，Agent 会自动按需加载 `SKILL.md` 并严格按 7 阶段门禁执行。

---

## 四、7 阶段端到端标准流程详解

| 阶段 | 核心动作 | 强制门禁（Gate） | 标准产出物 | LNOI 复现实战示例 |
|---|---|---|---|---|
| **Stage 0**<br>拆解建表 | 抽取全部几何/材料参数；列全章节量化验收指标；数字化原图曲线 | 未建 `checkpoints.csv` 不开跑 | `paper_parameter_matrix.csv`<br>`checkpoints.csv`<br>`paper_fig*.csv` | 建 C1–C19 总表；数字化图 3-10~3-19；提前标出正文 $V_\pi L=3.6$ 与图 3-6d `4.0` 的矛盾 |
| **Stage 1**<br>几何门禁 | 建立唯一几何真源（派生坐标公式化）；导截面/顶视/折射率网格图 | **人工确认几何图无重叠/缺口、域数正确后再求解** | `geom_verify_*.png`<br>参数化主模型（`.mph/.aedt/.lms`） | COMSOL 16 域验证；Lumerical FDE 共形截面与双梯形切角 MMI 折射率网格验证 |
| **Stage 2**<br>单点交叉验证 | 先跑 1 个设计点；选最硬物理锚点在两款商业软件间交叉核对 | 双软件核心锚点互差 $< 0.05\%$ 后再放行大扫 | `design_point.csv`<br>`crosscheck.csv` | Lumerical FDE (`1.93182`) vs COMSOL `ewfd` (`1.93197`)，互差仅 **+0.008%** |
| **Stage 3**<br>分层扫描与级联 | 按“单参数敏感性 → 二维折中窗口 → 宽带频响 → 复数级联”推进 | 每次扫描实时核查 `NaN`、模式跳变与物理单调性 | 原始数据 `.csv`<br>商业软件原生图窗 `.png/.jpg` | 50 点 $V_\pi L$/损耗扫描；40 GHz 电极四参扫描；单端 I/O 复数 S 参数级联 5 mm 整器件 |
| **Stage 4**<br>五层偏差审计 | 偏差超判据时，按“取样→边界→材料→几何联动→论文自洽”逐层对照实验 | **禁止为凑数篡改物理参数**，所有根因落到代码行或闭式推导 | 消融对照 CSV<br>审计记录表 | 定位 `tOxMid=1.8→0.8 µm` 共形优化使 C1/C2/C4/C6 全面收敛；实锤图 3-11 对应 `gap≈20 µm` |
| **Stage 5**<br>解耦出图与质检 | 保留商业软件原生 2D 场图；所有曲线/等高线图用 `pub_style.py` 读 CSV 重绘 | 逐图视觉质检，消除标注/图例遮挡与字体缺字告警 | `figs_pub/*.png`（300 DPI） | 16 张全章统一出版级重绘图 + 原生 COMSOL/Lumerical 场图 |
| **Stage 6**<br>归档与出报告 | 按物理模块归档；更新 `handoff.md`；`pandoc + polish_docx.py` 出 Word | ZIP/OOXML 完整性校验、`ns0` 零命名空间污染 | `comsol32/ hfss/ opt34/`<br>`handoff.md`<br>`总报告.docx` | 产出 6.75 MB、9 张样式表、32 张高清图的第 3 章复现总报告 Word |

---

## 五、如何用于新课题的实验设计（DOE 实战指南）

除论文复现外，本 Skill 同样适用于**全新器件的仿真实验设计（Design of Experiments, DOE）**，建议按以下四步排布仿真矩阵：

1. **第 1 步：单因素敏感性筛选（One-Factor-At-a-Time, OFAT）**
   - 围绕初始设计点，每次只扫 1 个几何变量（如 `w_sig`、`w_gap`、`d_Au`、`d_SiO2`），快速画出“输入变量 → 目标指标”单调性与饱和区（例如发现 $d_{\mathrm{Au}} > 1.5\,\mu\text{m}$ 超过 3–4 倍趋肤深度后衰减饱和，无需盲目加厚金层）。
2. **第 2 步：双目标二维折中窗口（2D Trade-off Contour）**
   - 挑出最具权衡矛盾的两个参数（如 `etch × gap` 同时牵动 $V_\pi L$ 与金属吸收损耗），跑规则二维网格（如 `5 × 10 = 50` 点），把两张等高线叠在同一张图上，用约束红线（如 `Loss ≤ 0.1 dB/cm`）圈出可行设计窗口，直观选出帕累托最优点。
3. **第 3 步：宽带频响与子模块复数级联（Modular Cascading）**
   - 避免直接跑超大尺寸全三维电磁模型导致内存爆炸：把整器件拆成“I/O 过渡段（短、全波精确解）+ 均匀传输线（长、单截面提取 $\gamma, Z_0$）”，用复数 ABCD / S 参数矩阵在 Python 中秒级级联出任意调制长度 $L$ 的宽带 $S_{11}/S_{21}$ 与 EO 响应。
4. **第 4 步：制造容差分析（Fabrication Tolerance）**
   - 针对光刻线宽漂移（$\Delta W = \pm 0.5\,\mu\text{m}$）、对准偏移（$\Delta y = \pm 0.5\,\mu\text{m}$）、刻蚀深度偏差（$\pm 20\text{–}50\ \mathrm{nm}$）做专项扫参，对比不同拓扑（如普通矩形 MMI vs 2.4 µm 展宽切角 MMI）的工艺鲁棒性，直接指导流片版图定稿。

---

## 六、内置模板与脚本快速用法

### 1. 出版级统一绘图（`scripts/pub_style.py`）
将 `scripts/pub_style.py` 复制到项目的 `05_figs_pub/` 目录（或运行 `python scripts/init_project.py <项目路径>` 自动初始化）：

```python
import matplotlib.pyplot as plt
from pub_style import apply_style, plot_curve_with_markers, save_pub, C_NAVY, C_RED

apply_style(cjk=True)  # cjk=False 可一键切换 Times New Roman 全英文出版风
fig, ax = plt.subplots(figsize=(6.5, 4.0))
plot_curve_with_markers(ax, x, y_sim, color=C_NAVY, marker="o",
                        label="本工作仿真", design_x=5.0)
ax.plot(x_ref, y_ref, "--", color=C_RED, lw=1.8, label="论文对照")
ax.grid(True)
ax.legend(frameon=False)
save_pub(fig, "figs_pub", "fig_demo", vector=True)  # 同时输出 300 DPI PNG + 矢量 PDF
```

### 2. Markdown 一键导出出版级 Word 报告（`pandoc` + `scripts/polish_docx.py`）
在项目根目录（确保 Markdown 中的图片相对路径有效）运行：

```powershell
# 1) pandoc 转换（支持原生 Word 公式、管道表格与自动目录）
pandoc "总报告.md" -o "总报告.docx" `
  --from markdown+tex_math_dollars+pipe_tables+strikeout `
  --toc --toc-depth=3 --resource-path="."

# 2) 无损 OOXML 美化（深蓝表头+白字加粗、斑马纹、微软雅黑/Times New Roman、居中插图、A4 2.2 cm 页边距）
python "$env:USERPROFILE\.agents\skills\paper-sim-repro\scripts\polish_docx.py" "总报告.docx"
```

> **注意**：`polish_docx.py` 仅使用 Python 标准库（`zipfile` + `xml.etree.ElementTree`），并通过 `iterparse(events=('start-ns',))` 完整保留所有 OOXML 命名空间，零外部依赖、零 `ns0:` 污染。

---

## 七、三大商业软件核心避坑摘要

完整避坑清单见 [references/solver_pitfalls.md](./references/solver_pitfalls.md)，高频要点速查：
- **COMSOL 6.4**：静电场必补 `ChargeConservation (cc1)` 防 `fsp1` 覆盖材料；动态查 `dataset` 对应 `sol1/sol2`；`Image2D` 设 `size='manualweb'` + 绑定缩放 `view2d`；运行目录用纯 ASCII 并 `try/catch` 清理 Server。
- **HFSS / PyAEDT 2026 R1**：用 `450 µm` 真实厚硅衬底 + 固定端口顶高 `90–120 µm`；读 $Z_0/n_p/\alpha$ 不归一化，评 S 参数归一化至 `50 Ω`；沿 `+X` 传播时转置各向异性张量；仅给 `AIR` 非端口面加 `Radiation`；扫频直调 `odesign.Analyze("Setup1 : Sweep1")`。
- **Lumerical MODE 2026 R1**：MMI 容差必用 `Mode Expansion` 读纯基模 `T_forward`；弯曲偏移用原生 `bent waveguide` FDE 求解器；所有 3D 梯形共形几何统一收敛到单个 `lum_geom.py`。

---

## 八、常见问题（FAQ）与持续演进

- **Q1：复现结果和论文差 10%–15%，该不该调介电常数硬凑？**  
  **绝对不要。** 请按 [references/root_cause_checklist.md](./references/root_cause_checklist.md) 做 5 层控制变量排查。若已确认模型与全章口径严格自洽，应如实记录物理偏差与论文自身疑点，保持科研诚实与跨模块一致性。
- **Q2：Word 正打开旧报告时重新导出报错 `PermissionError` 怎么办？**  
  关闭 Word 后再运行，或输出为 `总报告_v2.docx` 避免文件锁冲突。
- **Q3：如何不断增强这个 Skill？**  
  见下方第九节的自我成长闭环机制。

---

## 九、自我成长机制（Self-Evolution：越用越强的科研 Skill）

本 Skill 内置 **Stage 7（Self-Evolution Protocol）**，专门为“长期做不同器件（无源滤波器、微环调制器、光栅耦合器、波分复用器、超表面等）”设计了**知识复利闭环**：

1. **做新任务前自动查库**：启动新课题时，Agent 先检索 [domains/_index.md](./domains/_index.md) —— 如果你之前做过同类器件，直接加载对应的 `domains/<device>.md`（几何真源、硬锚点、避坑经验），避免从零踩坑。
2. **做完任务后自动沉淀**：每完成一篇论文或一种新器件（比如你刚做完一个无源微环或光栅耦合器），只需在收口时说一句*“把这次的经验沉淀到 `paper-sim-repro`”*，Agent 会自动：
   - 把新踩的软件 API/边界/网格坑追加到 [references/solver_pitfalls.md](./references/solver_pitfalls.md)；
   - 基于 [domains/_template.md](./domains/_template.md) 生成一张新的领域卡片（如 `domains/passive_mrr.md`）并登记到 [domains/_index.md](./domains/_index.md)；
   - 在 [CHANGELOG.md](./CHANGELOG.md) 追加一条成长记录。
3. **一键同步到 GitHub**：每次沉淀完后只需运行 `git add . && git commit -m "learn: add <device> domain card" && git push`，你的 GitHub 仓库就会像科研活字典一样持续长大。
