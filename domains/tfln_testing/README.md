# TFLN 工艺、PDK 版图与高频测试闭环（`tfln_testing/`）

本目录沉淀流片版图与实测反演经验卡片，规划演进方向：
- **PDK 版图与 DRC**：SITRI LNOI PDK 参数化单元（KLayout GDS）、刻蚀负载与工艺容差补偿
- **电学与电光测试**：VNA SOLT/TRL 校准、去嵌入（De-embedding）、从实测 $S_{11}/S_{21}$ 反演 $\alpha(f), Z_0(f), n_p(f)$
- **直流与可靠性**：热光偏置点漂移（DC Drift）、消光比与半波电压 $V_\pi$ 实测拟合

> 完成实测反演或 PDK 版图闭环后，按 `domains/_template.md` 在本目录新增卡片并登记至 `domains/_index.md`。
