# Optics 七阶段研究结论与复核入口

**版本**　以本地 `main` 的 `f6239547d4ef5629701d1f3223460b386cacdadb7699f770fe40ed6b29d97a12` 为基线。本页汇总五卷候选推导。独立人审和新推论的专项优先权核查仍未完成，未向期刊投稿。

**端点修订**　[第五卷 §§5.2–5.3](../../../theory/annular-pupil/spectral-information/Optics-V-labels.md)已按[复审 §2 的反例](../../../reviews/annular-pupil/mathematical/labels-and-masks/Optics-V-反例导向复审.md)修订。测度版 Abel 引理只恢复 $[a,c)\cap[L,S]$ 上的对角解析芽。下一段从 $c$ 开始，末段严格越过 $S$，以覆盖接缝和上端点的原子。

[研究基线与导航](../../../../docs/Optics-仓库分析与复核导航.md) · [理论优先权核查](../../../literature/general/Optics-理论优先权核查.md) · [数学复核记录](../../../reviews/general/mathematical/foundations/Optics-数学复核记录.md) · [复现材料与证书](../../../reproducibility/spectral-information/README.md)

## 核心结果

**固定硬环形光瞳。** 已知遮挡比 $\rho$ 和正谱带 $[L,S]$，位置与光谱可任意相关。已知完整开片方形窗命中概率，单位增益、无色位移。设 $B=S/L,\ B_C=1/\rho,\ B_X=(1+\rho)/(1-\rho)$。

- 普通场可辨识的纯谱权重由 $1,s$，以及 $B<B_C$ 时的 $s^3$ 和 $B<B_X$ 时的 $\log s$ 张成。第三卷增补了允许原子的逐点有界 Borel 版本。
- 若 $s$ 正比于波长，两个光源可有相同全部观测、相同空间边缘和相同平均波长，平均光子能量却不同。目标差能否达到有用的量级仍需定量论证。
- 对任意固定有限带宽，精确可辨识不保证有限入射下能以 $n^{-\epsilon}$ 达到一致精度。第三卷给出了有界平移域的风险对偶式、固定带宽下界和接触前的必要计数，未主张已取得匹配上界。

**第五卷提出两个针对开放问题的候选解。** 下表中的数字指新增命中标签的最少数量。所有标签共用同一空间核。

| 同时恢复三次矩、对数矩 | 开带内部实解析 | 任意 Borel 可测 |
| --- | ---: | ---: |
| $B<\min(B_C,B_X)$ | 0 | 0 |
| $\min(B_C,B_X)\le B<\max(B_C,B_X)$ | 1 | 1 |
| $B=\max(B_C,B_X)$ 且 $B_C\ne B_X$ | **2** | **1** |
| $B=B_C=B_X=1+\sqrt2$ | **1** | **1** |
| $B>\max(B_C,B_X)$ | 2 | **1** |

两阈值重合只能发生在 $\rho=\sqrt2-1$。此时第五卷的一个解析标签在端点无限阶平坦，只在开区间要求实解析。若要求跨端点解析，此处候选答案变为 2。任意 Borel 类的一标签上界可由连续但无局部 BV 代表的概率函数实现。将其截断到有限分辨率会改变假设。

## 七个阶段的证据与限制

| 阶段 | 可复查推导 | 本轮判断 |
| --- | --- | --- |
| 1　反例审查 | [第三卷 §1](../../../theory/annular-pupil/spectral-information/Optics-III-spectral.md)及[第一卷](../../../theory/annular-pupil/spectral-information/Optics-I-O1-O3-S2.md) | 没有发现推翻既定连续分类的反例。指出点源与有限谱线为何不同，并给出单谱点检验 |
| 2　实际物理量 | [第三卷 §2](../../../theory/annular-pupil/spectral-information/Optics-III-spectral.md) | 平均能量、方差、子带比例、标准通带、颜色比值及已知正效率 |
| 3　光子计数 | [第三卷 §3](../../../theory/annular-pupil/spectral-information/Optics-III-spectral.md) | 风险刻画与下界。利用第六阶段的端点构造回填了三次矩的加强下界 |
| 4　Optica | [第三卷 §4](../../../theory/annular-pupil/spectral-information/Optics-III-spectral.md) | 依据期刊公开说明及四篇论文作对照，建议先完成人工复核和物理量级示例 |
| 5　透明圆孔形状 | [第四卷](../../../theory/clear-pupil/shape-and-targets/Optics-IV-Airy.md) | 已知入射谱下 $a,ad_1,ad_2$ 对 $s$ 均仿射的充要判据，外部信息层级，固定光滑度闭隙下界。没有将目标各向同性扩展到所有权重 |
| 6　解析类大临界 | [第五卷 §1–4](../../../theory/annular-pupil/spectral-information/Optics-V-labels.md)及[第二卷](../../../theory/annular-pupil/spectral-information/Optics-II-A1-A7.md) | 新的候选证明依赖频率多项式分离引理、端点余量和边缘配对。原稿及第二卷保留其当时的开放状态 |
| 7　任意可测类 | [第五卷 §5–6](../../../theory/annular-pupil/spectral-information/Optics-V-labels.md) | 测度版 Abel 引理和逐段外缘恢复。区分精确单射与最坏情形一致估计 |

## 风险最高的证明环节

1. **第五卷 §3–4。** 独立重做多项式模的移动极点消去，确认常系数频率分母、零频至多一次损失、有限端点消失阶可以同时满足。若此引理未获接受，不能把不重合大临界处的解析下界当作定论。
2. **第五卷 §5。** 独立核对 Abel 半积分后弱求导的阶数、奇异谱测度及末端谱线。此处独立于 §3 的算子分离证明。
3. **第三卷 §3.3。** 核对端外插值总变差、归一化后固定差异与极限量词。固定 $\rho,L$，由缩短谱带上端接近临界，不能改写成任意光瞳变化的实际曝光公式。

## 检查记录

[独立符号复核脚本](../../../reproducibility/spectral-information/Optics-III-V-check.py) 使用 Python 3.14.3 与 SymPy 1.14.0。初次编写脚本时把 Euler 算子展开写错，三次幂检查触发失败。已改为按 $E^2(E-1)(E-3)$ 因式顺序求值，重新执行通过 90 项有限检查。覆盖测光响应与插值 30 项，透明圆孔 31 项，归一导数行、移动极点和有限点秩 20 项，二进变差下界 9 项。单点行秩和有限网格只作例子。没有用这些检查取代解析性、无穷维秩、支撑或统计一致性的证明。

本轮未运行仓库内的光学传播程序，未对真实仪器、巡天剪切偏差作验证。已刊论文只说明相关理论与实验叙事，无法保证期刊录用。
