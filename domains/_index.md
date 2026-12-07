# TFLN 光调制器领域知识库索引（`domains/`）

按薄膜铌酸锂（TFLN / LNOI）调制器四大核心研发主线分组沉淀；启动新课题前先查本表加载已有卡片，任务收口时按 `_template.md` 持续新增。

| 分支目录 | 领域卡片 | 器件 / 方向 | 核心仿真工具 | 状态 |
|---|---|---|---|---|
| `tfln_modulators/` | [tfln_mzm.md](./tfln_modulators/tfln_mzm.md) | 薄膜铌酸锂马赫-曾德尔调制器（调制区 + CPW + 无源） | COMSOL 6.4 + HFSS 2026 + Lumerical MODE | ✅ 已验证 |
| `tfln_modulators/` | *待沉淀* | 折叠臂 MZM / 迈克尔逊 MRM / IQ 调制器 / 微环 MRR | COMSOL + Lumerical | 🌱 规划中 |
| `tfln_twe/` | [README.md](./tfln_twe/README.md) | CL-TWE 容性加载 T 形慢波电极（>100 GHz）/ 石英与背刻蚀衬底 | ANSYS HFSS / PyAEDT | 🌱 规划中 |
| `tfln_passive/` | [README.md](./tfln_passive/README.md) | 倒锥 SSC（<1.5 dB）/ 光栅耦合器 GC / PSR / 热光移相器 | Lumerical EME / 3D FDTD / COMSOL | 🌱 规划中 |
| `tfln_testing/` | [README.md](./tfln_testing/README.md) | SITRI PDK 版图（KLayout）/ VNA 校准与高频 EO $S_{21}$ 实测反演 | KLayout + Python 反演 | 🌱 规划中 |
