> Author review / triage, not submission or publication readiness. Original narrative remains separately preserved.

# 环形衍射信息极限：研究现状与论文取舍（作者审阅稿）

**目前最强的主线已由独立数学审阅通过，但仍需作者本人核验、文献等价性审查及明确模型边界。本摘要不是投稿或实际仪器性能报告。**

## 已经证明的核心结果

1. **精确可辨识性阈值。** 对固定且已知的理想归一化硬环形光瞳，设中心遮挡线性比例为 \(\rho\)，外圆截止频率倒数的真实波段为 \([L,U]\)。在规定的正、紧支撑且允许各波长形态独立变化的源先验中，未作光谱标签的真实方形像素 HIT/MISS 完整观测律，恰在 \(\rho U<L\) 时唯一确定所选三次谱权重协方差；等号和严格重叠都有正的不同源产生完全相同观测律。特定已知的逆三次光学存活率 \(\eta=c(L/s)^3\) 使该相对加权目标变成普通真实入射源协方差。这不是实际望远镜透过率结论。
2. **有限光子信息限制和补救。** 在固定单位接纳增益、同一个源先验和有界实际扫描范围内，靠近上述阈值时，未标签记录的统一一致估计需要比任何固定的逆间隙多项式预算更强的条件。在限定的自由设计理想标签类中，严格分离所需的附加 HIT 标签最少为零，接触与重叠最少为一；一枚与目标匹配的已校准标签便能恢复三次目标。每次真实入射仍只产生一种 T/O/M 结果。沿已知代数闭隙路径，在相同真实入射数下，未标签最坏误差不趋零，而合格的标签 iid 方案趋零。固定已知比例的实际标签实验已有上下界匹配的**对数风险尺度** \(\log(1/\mathrm{RMSE})=\Theta(\log n/\log\log n)\)，不是常数精确匹配、随间隙联合最优率或可用工程剂量。
3. **标签设计的新边界。** 若限定用每次实际记录的固定仿射分数直接恢复目标加权的方形原始均值，全部合格标签恰是 \(h=u+(v-u)h_{\rm span}\)，其中 \(h_{\rm span}=(s^3-L^3)/(U^3-L^3)\)，\(u,v\in[0,1]\)、\(u\ne v\)。全范围标签在**这一直接恢复族**内可统一随机重标记生成其他成员，在固定标记实验的 Blackwell 顺序下是唯一最大者（差一个标签交换）；直接无偏分数的局部方差也最小。新证明的非直接二次标签 \(h_2=s^2/U^2\) 则能借完整观测律的光学有符号奇次项及已知质量修正，识别同一三次目标；固定姿态以及相同姿态的重复有限入射实验中，它和全范围标签互不支配。因此前者不是所有可辨识光谱标签的全局最优者。二次标签的实际剂量率、任意自适应策略比较尚不纳入当前定理。
4. **真实源的正则性仍不足以消除慢率。** 对已审计的比例匹配标签，在具有统一正性和支撑余量的源类中，即使预先固定任意有限阶谱导数上界，或者采用一个固定复邻域内有界的 TV 值全纯谱源类，仍有真实正源构造和实际自适应 T/O/M 计数下界，保持上述次多项式误差尺度。它不是直接傅里叶数据的抽象噪声下界，也不涵盖任意更窄的先验、全部标签或普通无标签的精确别名。

## 现实尺度与目前不做的推断

HST 原始光学系统文献给出约 33% 的**直径遮挡比**。WFC3/UVIS F200LP 覆盖的名义 200–1000 nm 波长范围产生理想比例代理 \(\rho\lambda_+/\lambda_-\approx1.65\)；用 F350LP、F600LP 的名义蓝端和通道名义红端约得 0.94、0.55。这说明阈值是一个自然光学尺度，而非纯粹人为构造的极端参数。但名义滤光片截止、中心波长和带宽不等于真实闭谱支撑，真实 \(q\eta\) 的端点正性未知，且光瞳有蜘蛛支架、镜面支承、像差及探测器扩散等。**不能据此分类任何真实 HST 滤光片的可辨识性。** 原始来源：[HST Lallo 2012](https://doi.org/10.1117/1.OE.51.1.011011)，[WFC3 官方手册 §6.5](https://hst-docs.stsci.edu/wfc3ihb/chapter-6-uvis-imaging-with-wfc3/6-5-uvis-spectral-elements)，[Tiny Tim 光学建模 Krist 等 2011](https://doi.org/10.1117/12.892762)。

已经执行的小型傅里叶例子仅验证两个预定归一化光学积分和一个非零对照，实际构造的绝对协方差反差约为 \(10^{-2700}\)，没有生成真实方形像素或模拟计数。新的真实方形观测图**保持 HOLD**：尚没有经证明的固定紧支撑正归一化源对，同时满足无量纲协方差反差至少 \(10^{-6}\) 和预定姿态下可被 \(10^{-12}\) 级区间精度分辨的标签概率差。全场非零不保证有限网格上的数值反差。不得靠未经检验地放大源尺寸或重新调参通过门槛。

## 论文组织判断

- **主稿保留一条清楚链条：** 精确几何阈值及正反例 → 近阈值统计非均匀性 → 同真实入射预算下的最小一标签补救。已审阅的统一叙事和完整证明文件集保留，不静默增加新结论。
- **最值得补充的后续理论：** 全范围直接分数族的精确最优性与非直接二次标签的反例，应并列写入独立设计定理或短补充节，避免把局部最优误写成全局最优；相同姿态不可比较不推广到任意采集策略。谱正则性下界放入统计理论附录。已独立审阅的不同模糊核且单独支付参考光子的精确校准定理属于另一个观测模型，不混入同核标签计数比较。
- **现阶段优先事项：** 作者独立重构关键算子、端点通量和正源证明；在现实模型之外先构造规模明确且有意义的固定紧支撑数学见证，再决定是否做一个已预先登记的纯仿真。经典环形 OTF、已有衍射谱信息（[Langker 等，2026，预印本](https://arxiv.org/html/2610.41092v1)）、光谱加权采集及傅里叶逆问题的病态性都已有工作。现有检索没有在所查段落发现完全等价结论，但不能据此宣称优先权、投稿就绪或预测接收。

## 阅读入口（当前作者文件集）

以下位于 `focused_shear/manuscript/`，旧候选稿与审阅过的正文分别保存：

- [统一论文修订叙事](AUTHOR_ANNULAR_SINGLE_PAPER_NARRATIVE_REVISED.md)
- [环形阈值主证明与各证明文件映射](../../../theory/annular-pupil/spectral-statistics/ANNULAR_CUBIC_THRESHOLD_COMPLETE_PROOF_SHEET_MAP.md)
- [直接仿射族定理](../../../theory/annular-pupil/labels-and-masks/SCIENCE_ANNULAR_DIRECT_AFFINE_CUBIC_TAG_UNIQUE_GREATEST_FAMILY.md)及[独立审阅](../../../reviews/annular-pupil/mathematical/labels-and-masks/SCIENCE_ANNULAR_DIRECT_AFFINE_CUBIC_TAG_UNIQUE_GREATEST_FAMILY_INDEPENDENT_REDTEAM_AUDIT.md)
- [二次标签非直接定理](../../../theory/annular-pupil/labels-and-masks/SCIENCE_ANNULAR_QUADRATIC_TAG_EXACT_CUBIC_TARGET_NON_DIRECT.md)及[独立审阅](../../../reviews/annular-pupil/mathematical/labels-and-masks/SCIENCE_ANNULAR_QUADRATIC_TAG_EXACT_CUBIC_TARGET_NON_DIRECT_INDEPENDENT_REDTEAM_AUDIT.md)
- [实际标签自适应慢率下界](../../../theory/annular-pupil/labels-and-masks/SCIENCE_ANNULAR_MATCHING_CUBIC_TAG_ACTUAL_ADAPTIVE_SUBPOWER_LOWER.md)
- [不同模糊核单独付费参考精确范围](../../../theory/annular-pupil/labels-and-masks/SCIENCE_ANNULAR_DISTINCT_BLUR_TAG_PAID_REFERENCE_AND_NO_REFERENCE_ALIAS.md)
- [已经执行的微小傅里叶说明性检查](../../../reproducibility/author_arithmetic_check/ANNULAR_TOUCHING_TINY_FOURIER_ILLUSTRATION_ACTUAL_RUN_RECEIPT.md)

这里的独立审阅是已记录的静态研究复核，不是外部实物标定或作者本人签字；数学进展与历史原始文件能否完整恢复也应分开报告。
