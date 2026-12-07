# 领域卡片：薄膜铌酸锂马赫-曾德尔调制器（TFLN / LNOI MZM）

- **器件类别**：高速电光调制器（相位调制区 + 行波电极 + 光学无源器件）
- **推荐仿真工具链**：COMSOL 6.4 (`es + ewfd`) + ANSYS HFSS 2026 R1 (PyAEDT) + ANSYS Lumerical MODE 2026 R1 (`FDE + varFDTD`)
- **来源实证**：LNOI MZM 第 3 章全链路复现（19 项检查点 C1–C19）

## 1. 关键几何与材料真源
- **晶圆叠层**：X-cut LN 总厚 `0.6 µm`（刻蚀 `0.3 µm`、平板 `0.3 µm`、脊顶宽 `1.5 µm`、侧壁 `74°`），下包层 BOX `2.0 µm`，真实厚 Si 衬底 `450 µm`，金电极厚 `0.89 µm`（设计点 `w_sig=15.8 µm, w_gap=5.0 µm, w_gnd=100 µm`），共形 $\mathrm{SiO}_2$ 上包层 `0.8 µm`。
- **各向异性材料**：LN 静电/射频 $\varepsilon_r = \mathrm{diag}(27.9, 44.3, 44.3)$（光轴沿横向调制电场），光学 $n_e = 2.1376, n_o = 2.2111$，$r_{33} = 30.8\ \mathrm{pm/V}$；$\mathrm{SiO}_2$ $\varepsilon_r=3.8, n=1.444$；Si $\varepsilon_r=11.7$；Au $\sigma \in [4.1, 5.8]\times 10^7\ \mathrm{S/m}$。

## 2. 核心量化检查点
| 模块 | 关键指标 | 实证参考值 | 核心提取口径 |
|---|---|---|---|
| 调制区 | $\mathrm{TE}_0$ `neff` / 损耗 / 单臂 $V_\pi L$ | `1.9320` / `0.065 dB/cm` / `4.45 V·cm` (推挽 `2.22`) | COMSOL `cc1` 电荷守恒 + 原生 `IntSurface` + `0.8 µm` 共形包层 |
| 行波电极 | 40 GHz `Z0 / np / α`；5 mm 60 GHz `S21 / EO` | `45.19 Ω / 2.264 / 4.82 dB/cm`；`-3.09 / -1.34 dB` | `450 µm` 衬底 + 波端口双口径 + 单端 I/O 复数级联 |
| 无源器件 | $R=100\,\mu\text{m}$ 偏移；1×2/2×2 MMI；10 µm 端面耦合 | `+0.06/-0.06/+0.12 µm`；IL `<0.22 dB`, ER `29.6 dB`；`6.00 dB/facet` | FDE 原生弯曲 + varFDTD `Mode Expansion` 纯基模容差 |

## 3. 本领域专属避坑
- 3.2 节上包层若按旧示意图画成 `1.8 µm` 会分流电力线使 $V_\pi L$ 偏高，统一为 `0.8 µm` 共形包层后 C1/C2/C4/C6 全面收敛；
- 3.3 节 `H_SUB=20 µm` + 底 PEC 会压成 ~28 Ω 微带，必须 `450 µm` + 固定 `z_port_top ≈ 90–120 µm`；
- 3.4 节 MMI 容差必须用 `Mode Expansion` 纯基模 `T_forward`，否则高阶模会淹没 4 条 taper 曲线的分层。
