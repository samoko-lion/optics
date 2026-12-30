# P1：科研证据范围与既有发表规范（2026-12-28）

本次仅进行学术文献与发表规范的范围核查；未重做既有光学数值案例、提出新计算/设计，或验证物理性能。

| 来源 | 原文位置与已有覆盖 | 对独立成文的限制 |
| --- | --- | --- |
| [Optica 审稿培训 Module 5](https://opg.optica.org/content/reviewer/cert/module/assessing-technical-quality/lessonid/1)，[Reproducibility](https://opg.optica.org/content/reviewer/cert/module/assessing-technical-quality/lessonid/2) | 分别讨论基础假设、理论框架、计算/实验支撑及独立复现；结果不能超出证据范围。 | 已有基本审查框架，不是所有数学与物理结论的单一证据等级。 |
| [NASEM, Reproducibility and Replicability in Science (2019)](https://nap.nationalacademies.org/resource/25303/R%26R.pdf) pp.1–2 | 区分同一数据与方法的计算复现和独立数据的研究重复；后者成功不必然证明原结论正确。 | 不能把重复产生同一数字或资料公开本身视为正确性证明。 |
| [Midtvedt et al., Nanophotonics 11, 3189–3214 (2022)](https://doi.org/10.1515/nanoph-2022-0197)，[公开全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC11501725/) §5.3、§6 | 在光学深度学习背景下，讨论合成与实验验证；按公开数据/模型/代码、依赖可安装性、完整重现程度给出铜银金复现建议，并引入 DOME。 | 把复现性分级引入光学已经有先例；其范围不等同全部数值证明。 |
| [Hauptman, Evolutionary Algorithms in Biomedical Optical Imaging, Photonics 14(1), 25](https://www.mdpi.com/2304-6732/14/1/25)，2026-12-26 在线，§2.2、Tables 3–6、§6.3 | 44 项研究，八个记录维度，含验证条件、成本、对照结果和缺失；不同层级的验证与结果类别分开，跨任务不可直接排名。 | 直接排除广泛的“首次对计算光学研究进行系统证据分级”论断；范围限于特定生物医学成像研究，不能据此声称已覆盖所有光学问题。 |

补充线索：[Piprek, Guidelines for publishing simulation papers (NUSOD, 2017)](https://www.nusod.net/www.nusod.org/2021/Guidelines%20for%20publishing%20simulation%20papers.pdf)，第2–6条，代理复查提示已讨论模型适用性、参数不确定性、测量证据、推测与复现材料；根本轮未独立打开该 PDF，故不作为唯一结论依据。

## 决策

- **NO-GO（独立理论论文）**：提出新的普遍证据等级、区分理论/仿真/实验，或重述通用可重复性标准，不是新的光学定理。
- **GO（项目内科研质量）**：已报告的结果明确为数学结论、数值观察、文献证据或未验证解释；严格区分假设下的逻辑成立与真实世界适用性。
- **HOLD（狭义元研究）**：须先有不同于现有审查的独立科学问题及可靠、明确的原文证据。仅再造分类、打分或扩充表格，不足以冲击高水平期刊。

[Optica 审稿标准](https://opg.optica.org/resources/author/Optica_Research_Article_Letter_criteria_Sept_2021.pdf)要求显著科学影响，且接纳理论、实验和应用成果；[Optics Continuum 官方范围](https://opg.optica.org/content/journal/about/item/optcon/about)另明确接纳阴性结果及复现研究。复现案例具有价值，但不应因可发表而与独立高影响研究混同。未做穷尽性优先权检索。

## 2026-12-30：决策相关性与已发表先例

- [Park & Park, arXiv:2612.15160v3](https://arxiv.org/html/2612.15160v3)，Fig. 5c 与 Results：作者报告两种计算模型对各自产物的预测排名，在统一的更细离散参考上反转。这个例子说明数值证据的科学意义可以直接关联决策，而不只关联平均误差或速度。该比较来自作者自己的仿真，并非独立复现、连续模型严格误差界或实物验证；Discussion 也明示没有制造该器件。文中的加速倍率针对迭代比较，不等同于完整工作流程的实测加速。
- [Pomplun & Schmidt, SIAM J. Sci. Comput. (2010)](https://doi.org/10.1137/090760271)，出版社摘要：已报告面向三维电磁散射的快速输出误差估计与数值示例。这是快速电磁计算的输出认证已有先例，不支持笼统的首次认证声明；该摘要不足以证明连续物理性能或制造容差的保证。
- **判断：** 同一科学结果可以具有不同类型和强度的证据。P1 维持 HOLD（独立成文），本次只核实原文的证据与先例边界；没有新的算法、定理或仿真结果，也未改动三篇主研究。
