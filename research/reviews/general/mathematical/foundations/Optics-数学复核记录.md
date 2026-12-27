# Optics 数学复核记录

本地版本为 `f6239547d4ef5629701d1f3223460b386cacdadb7699f770fe40ed6b29d97a12`。复核日期为 2026-12-28。由 Codex 按 O1–O3、S2、A1–A7 的顺序进行解析推导。状态只表示此次重建能否闭合。原人工签署清单保持不变。

**结论**　指定的 11 项在各自陈述范围内均有闭合推导，未发现要求改动主定理的矛盾。解析标签在较大临界值处的一般最小数仍介于 1 和 2。明确保留这个开放点，包括两阈值相等的情形。

- [第一卷 · 从真实窗口观测到两个临界反例，再到有限分离谱段](../../../../theory/annular-pupil/spectral-information/Optics-I-O1-O3-S2.md)
- [第二卷 · 解析标签的全部分支与低列主部构造](../../../../theory/annular-pupil/spectral-information/Optics-II-A1-A7.md)
- [独立符号复核脚本](../../../../reproducibility/spectral-information/Optics-符号复核.py)

## 一、逐项判决

| 编号 | 本次判断 | 可复查位置 | 最重要的核对 |
| --- | --- | --- | --- |
| O1 | 成立 | I §2 | 真光瞳自相关、混合项的弦长因子、真实入射归一化、窗口乘子的零线 |
| O2 | 成立 | I §3 | 保持相同的源相位，左右带符号实射线及上下边界分别使用。两个严格条件各自充分 |
| O3 | 成立 | I §4–6 | 弱算子给四维必要空间。两个临界反例对三次矩、对数矩的响应矩阵为非退化对角阵 |
| S2 | 成立 | I §7 | 各段有正间隔。整条实际混合场清零后才可扣除。对有孔集合只给包络充分性 |
| A1 | 成立 | II §2.1、2.3 | 只需两端 Wronskian 非零，无须在所有内部点可逆 |
| A2 | 成立 | II §5、6.1–6.2 | 用二阶零保留对数平方矩，直接构造十二个物理行的局部解 |
| A3 | 成立 | II §3–4 | 处理负实幂、端点分布，支付额外导数所需的零点阶数，接触时无需加宽谱带 |
| A4 | 成立 | II §2.2–2.3 | 在原八列中消去唯一关系后，再除一个可去因子。两个端点采用同一相容标签系数 |
| A5 | 成立 | II §5、6.3 | 在 −4 和 −1 两个 Mellin 中心匹配。乘回仿射分母后，四次矩和带一次幂的对数矩给出两项差异 |
| A6 | 成立 | II §5、6.4–6.5 | 在 −3、−2、0 配对。线性项的平移补偿保留，允许线性系数为零 |
| A7 | 成立 | II §1、7 | 每一个固定标签各有一个反例对。量词不能改成一对源同时击败所有标签 |

**阅读建议**　独立人审优先看 I 式 (I.9)、(I.12) 及 II 式 (II.6)–(II.11)。A2、A5、A6 的主体证明采用本次重建的局部主部法。已存代理复核记录针对原稿路线，不能被当成这条替代推导的签字。

## 二、与原稿长证明交叉核对



### A2 的原十五行路线

原稿把 $P^*(p+2j)/P^*(p)$ 写成 $p r_j$（这里只对 $j\ge1$ 用此记号，与第一卷的 $r_j$ 相差分母）。令 $F$ 暂指正指标列向量，$F_0=-p rF$。导数行要求 $(r+pr')F=0$，所以 $F_0=p^2r'F$ 且 $F_0'=-prF'$。取 $U_j=a_j(p)/(p+2j)$，$w_j=b_j(p)/(p+2j)$，$v=U-r$。原稿规定

$$
 vF=pD_+,\quad wF=-pD,\quad v'F=pD_+',\quad w'F=-pD'.
$$

把前两项乘 $D,D_+$ 相加恒零。对系数行求导后相加也为零，分成 $p(D'D_+-D_+'D)$ 及相反数。由 $U(0)=0$，第一式加清孔导数行再除 $p$，零点给 $(U'+r')F=D(2)$。第三式给 $(U'-r')F=0$。相减得 $F_0''(0)=D(2)>0$。七个未移位行对应外、内清孔各两个，实际混合两个，辅助低频一个。两个幂移位各四行。零点处辅助低频行由 $\widetilde D(p)\sim(4u\ell/\pi)/p$ 给出 $a_j'(0)$ 项。由第二卷 §3.2 得行独立。与替代路线的 $F_0''(0)=2$ 只有归一化差异。

### A5 的原宽带余子式路线

按原文 §2–4，先造三个辅助组。统一借助第二卷 §3.2 的高列选取。在中心 $-4$，以低列 $(1,c,0)$ 消去移位一行的极点，取普通、移位一、普通导数各两行的高列方阵解，得到被 $1,s,\log s$ 消去而保留四次矩的 C 组。这里 $c=1/(6\rho)$。清孔行先除以高参考 $P^*(p+2J)$，对数行对归一化后的行求导，故只出现有理式、平移和紧支撑变换。低列要先相加再清极点。若分母在中心可去，先乘平滑紧支撑变换，再按 II (II.9) 后的原函数公式除因子。采用行列式和伴随矩阵给出有限宽辅助解，主元行列式在中心非零。

X 组取 A3 的幂集合 $\{-1,0,2\}$，乘回 $s^{-1}$ 后消去 $1,s,s^3$，保留 $s\log s$ 矩。共同乘 $p$ 令裸对数矩为零，$-1$ 处的导数仍非零。L 组在 $p=2$ 以六行再加移位三的混合分量选七个正指标列，由最大余子式消去六行，保留第七行。径向整体乘 $r^6$ 后，三次矩加权混合场在 $-1$ 的 Mellin 值等于移位前在 5 的值，非零。这个径向乘法只提高指标，保持各原零场。

按原稿对三次矩加权的 C、L 与对数加权的 X 响应作归一化，在 $p=-1$ 分别有 $C=(1+\rho)C_4 e_1,\ X=(1+\rho)X_1e_1,\ L=0$，且 $\det(e_1,L')\ne0$。三对行列式均能除以 $p+1$。记循环余子式除后为 $\mu_C,\mu_X,\mu_L$，则 $\mu_CC+\mu_XX+\mu_LL=0$。前两系数在 $-1$ 的值非零，符号相反的两项正好补偿。给 C、L 源的系数用 $\mu(p+3)/a_3$，给 X 源用 $\mu_X(p)/a_L$，乘 $s^3$ 时参数减三，故场级相消。该原路线与 II §6.3 的两个主部中心一致。

### A6 的原双中心路线

原稿 C 组可由 II §2 中 $h$ 取归一化对数、$k=0$ 的 A4 子例产生，保留三次矩，消去普通与对数两种加权的清孔和及混合场，再共同平滑。X₁ 由 A3 的 $0,1,3$ 三个幂得对数矩非零。加原源的 $t r^2$ 倍可使对数场的二次系数也非零。X₂ 在正点对普通和两个幂的六个物理行再加 $\rho^2 T'-(1+\rho^2)V'$ 选七个高列。额外行在外圆单独活动区出现非零对数项而独立。故可令对数响应的相应对比不恒零。对两个中心各选一次足够高的偶幂平移保证该对比的 Mellin 配对非零，否则所有对应偶矩为零，和连续性矛盾。再取线性组合避开至多两个坏系数。

两中心 $0,-2$ 的物理残差分别由常数项、二次项控制。归一后各自共线，X₁ 在两处非零，X₂ 在两处为零且导数横向非零。故 $K=\det(X_1,X_2)/[p(p+2)]$ 在两处均非零。令 $\mu(p)=K(p+1)K(p+3)$。则

$$
 \mu(p-1)=K(p)K(p+2),\qquad
 \mu(p-3)=K(p-2)K(p),\qquad \mu(-3)=K(-2)K(0)\ne0.
$$

原稿把前两式的公共因子提出来后，另两个辅助源可用二维余子式消去剩余两个分量，第三式保留三次矩。若只消除 $p=0$ 的行列式零点，会在 $-2$ 处损失三次矩。这与 II §6.4 的线性项补偿吻合。两条路线最后均通过十六行有限插值和全域修正进入实际谱带。

## 三、独立符号复核

用 Python 3.14.3、SymPy 1.14.0 执行随附脚本。100 个标量等式通过，其中包括若干逐分量的零项检查，不能解释为 100 个独立定理。检查覆盖清孔端点通量、两种清孔系数恒等式、混合行转置与递推、A2/A5/A6 局部 Laurent 主部、混合场的移位消去及原路线余子式代数。支撑、延拓、秩、正性和量词由两卷文字推导承担。未执行仓库的研究代码，未增加任何界面或性能测试。

## 四、版本及证据定位

以下链接指向当前电脑上的本地文件。行号按所列提交的原文件计算。定位表中的复核记录只用于比对。主卷已经给出重建所需的方程和论证。


| 主题与原文行号 | 原文 | 既有复核 |
| --- | --- | --- |
| O1–O3 · 主命题 7–102 | [证明](../../../../theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART.md) | [数学](../../../annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART_PHYSICAL_REVIEW.md) |
| O2 · 清孔分离 6–61 | [证明](../../../../theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_STRICT_SEPARATOR_INCIDENT_CUBIC_SCALAR_OBSERVABILITY.md) | [数学](../../../annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_STRICT_SEPARATOR_INCIDENT_CUBIC_SCALAR_OBSERVABILITY_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_STRICT_SEPARATOR_INCIDENT_CUBIC_SCALAR_OBSERVABILITY_PHYSICAL_REVIEW.md) |
| O2 · 对数及中性 7–54 | [证明](../../../../theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_STRICT_CROSS_COLLAR_AND_CUBIC_ORTHOGONALITY.md) | [数学](../../../annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_STRICT_CROSS_COLLAR_AND_CUBIC_ORTHOGONALITY_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_STRICT_CROSS_COLLAR_AND_CUBIC_ORTHOGONALITY_PHYSICAL_REVIEW.md) |
| O3 · 弱方程 6–109 | [证明](../../../../theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_STEP_ACTUAL_WEAK_DFINITE_ANNIHILATOR_RAW_SPECTRAL_ALIAS.md) | [数学](../../../annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_STEP_ACTUAL_WEAK_DFINITE_ANNIHILATOR_RAW_SPECTRAL_ALIAS_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_STEP_ACTUAL_WEAK_DFINITE_ANNIHILATOR_RAW_SPECTRAL_ALIAS_PHYSICAL_REVIEW.md) |
| O3 · 三次矩接触 11–108 | [证明](../../../../theory/annular-pupil/spectral-statistics/SCIENCE_ANNULAR_TOUCHING_ENDPOINT_FLUX_CUBIC_ALIAS.md) | [数学](../../../annular-pupil/mathematical/spectral-statistics/SCIENCE_ANNULAR_TOUCHING_ENDPOINT_FLUX_CUBIC_ALIAS_INDEPENDENT_REDTEAM_AUDIT.md) · [物理](../../../annular-pupil/physical/spectral-statistics/SCIENCE_ANNULAR_TOUCHING_ENDPOINT_FLUX_CUBIC_ALIAS_INDEPENDENT_PHYSICAL_AUDIT.md) |
| O3 · 对数接触 23–150 | [证明](../../../../theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_LOG_CROSS_TOUCHING_EXACT_POSITIVE_ALIAS.md) | [数学](../../../annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_LOG_CROSS_TOUCHING_EXACT_POSITIVE_ALIAS_INDEPENDENT_REDTEAM_AUDIT.md) · [物理](../../../annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_LOG_CROSS_TOUCHING_EXACT_POSITIVE_ALIAS_INDEPENDENT_PHYSICAL_AUDIT.md) |
| O3 · 谱边缘提升 11–73 | [证明](../../../../theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_CROSS_CONTACT_OVERLAP_ACTUAL_ALIAS.md) | [数学](../../../annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_CROSS_CONTACT_OVERLAP_ACTUAL_ALIAS_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_CROSS_CONTACT_OVERLAP_ACTUAL_ALIAS_PHYSICAL_REVIEW.md) |
| S2 · 分离谱段 27–105 | [证明](../../../../theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_SPECTRAL_ISLANDS_EXACT_LOG_CLASSIFIER_AND_JOINT.md) | [数学](../../../annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_SPECTRAL_ISLANDS_EXACT_LOG_CLASSIFIER_AND_JOINT_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_SPECTRAL_ISLANDS_EXACT_LOG_CLASSIFIER_AND_JOINT_PHYSICAL_REVIEW.md) |
| A1 · 八列独立 17–138 | [证明](../../../../theory/annular-pupil/labels-and-masks/SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_SINGLE_MASK_CUBIC_CLEAR_OVERLAP_ALIAS.md) | [数学](../../../annular-pupil/mathematical/labels-and-masks/SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_SINGLE_MASK_CUBIC_CLEAR_OVERLAP_ALIAS_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/labels-and-masks/SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_SINGLE_MASK_CUBIC_CLEAR_OVERLAP_ALIAS_PHYSICAL_REVIEW.md) |
| A2 · 对数分母 18–141 | [证明](../../../../theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_V4_RATIO_LOG_DENOMINATOR_STRICT_CROSS_LOG_ALIAS.md) | [数学](../../../annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_V4_RATIO_LOG_DENOMINATOR_STRICT_CROSS_LOG_ALIAS_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_V4_RATIO_LOG_DENOMINATOR_STRICT_CROSS_LOG_ALIAS_PHYSICAL_REVIEW.md) |
| A3 · 共同乘子 7–42 | [证明](../../../../theory/annular-pupil/labels-and-masks/SCIENCE_HARD_ANNULUS_FINITE_EXCLUSIVE_RATIO_MASK_FAMILY_COMMON_MULTIPLIER_LOG_ALIAS.md) | [数学](../../../annular-pupil/mathematical/labels-and-masks/SCIENCE_HARD_ANNULUS_FINITE_EXCLUSIVE_RATIO_MASK_FAMILY_COMMON_MULTIPLIER_LOG_ALIAS_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/labels-and-masks/SCIENCE_HARD_ANNULUS_FINITE_EXCLUSIVE_RATIO_MASK_FAMILY_COMMON_MULTIPLIER_LOG_ALIAS_PHYSICAL_REVIEW.md) |
| A3 · 任意实幂 19–126 | [证明](../../../../theory/annular-pupil/labels-and-masks/SCIENCE_HARD_ANNULUS_FINITE_REAL_POWER_MASK_FAMILY_EXACT_SINGLE_CONTACT_LOG_ALIAS.md) | [数学](../../../annular-pupil/mathematical/labels-and-masks/SCIENCE_HARD_ANNULUS_FINITE_REAL_POWER_MASK_FAMILY_EXACT_SINGLE_CONTACT_LOG_ALIAS_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/labels-and-masks/SCIENCE_HARD_ANNULUS_FINITE_REAL_POWER_MASK_FAMILY_EXACT_SINGLE_CONTACT_LOG_ALIAS_PHYSICAL_REVIEW.md) |
| A3 · 端点正则性 15–80 | [证明](../../../../theory/annular-pupil/labels-and-masks/SCIENCE_HARD_ANNULUS_FINITE_REAL_POWER_RATIO_MASK_EXACT_SINGLE_CROSS_CONTACT_LOG_ALIAS.md) | [数学](../../../annular-pupil/mathematical/labels-and-masks/SCIENCE_HARD_ANNULUS_FINITE_REAL_POWER_RATIO_MASK_EXACT_SINGLE_CROSS_CONTACT_LOG_ALIAS_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/labels-and-masks/SCIENCE_HARD_ANNULUS_FINITE_REAL_POWER_RATIO_MASK_EXACT_SINGLE_CROSS_CONTACT_LOG_ALIAS_PHYSICAL_REVIEW.md) |
| A4 · 二次合流 19–106 | [证明](../../../../theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_EXCEPTIONAL_V4_POWER_DENOMINATOR_SECOND_CONFLUENCE_CUBIC_ALIAS.md) | [数学](../../../annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_EXCEPTIONAL_V4_POWER_DENOMINATOR_SECOND_CONFLUENCE_CUBIC_ALIAS_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_EXCEPTIONAL_V4_POWER_DENOMINATOR_SECOND_CONFLUENCE_CUBIC_ALIAS_PHYSICAL_REVIEW.md) |
| A5 · 仿射分母 53–199 | [证明](../../../../theory/annular-pupil/foundations/SCIENCE_HARD_ANNULUS_V4_AFFINE_NONCONSTANT_DENOMINATOR_MIXED_NUMERATOR_STRICT_BOTH_ALIAS.md) | [数学](../../../annular-pupil/mathematical/foundations/SCIENCE_HARD_ANNULUS_V4_AFFINE_NONCONSTANT_DENOMINATOR_MIXED_NUMERATOR_STRICT_BOTH_ALIAS_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/foundations/SCIENCE_HARD_ANNULUS_V4_AFFINE_NONCONSTANT_DENOMINATOR_MIXED_NUMERATOR_STRICT_BOTH_ALIAS_PHYSICAL_REVIEW.md) |
| A6 · 常数分母 15–151 | [证明](../../../../theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_CONSTANT_DENOMINATOR_LINEAR_CUBIC_LOG_STRICT_BOTH_ALIAS.md) | [数学](../../../annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_CONSTANT_DENOMINATOR_LINEAR_CUBIC_LOG_STRICT_BOTH_ALIAS_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_CONSTANT_DENOMINATOR_LINEAR_CUBIC_LOG_STRICT_BOTH_ALIAS_PHYSICAL_REVIEW.md) |
| A7 · 分支覆盖 28–71 | [证明](../../../../theory/annular-pupil/labels-and-masks/SCIENCE_HARD_ANNULUS_ANALYTIC_HIT_LABEL_EXACT_MINIMUM_STRICT_CASE_COVER.md) | [数学](../../../annular-pupil/mathematical/labels-and-masks/SCIENCE_HARD_ANNULUS_ANALYTIC_HIT_LABEL_EXACT_MINIMUM_STRICT_CASE_COVER_MATH_REVIEW.md) · [物理](../../../annular-pupil/physical/labels-and-masks/SCIENCE_HARD_ANNULUS_ANALYTIC_HIT_LABEL_EXACT_MINIMUM_STRICT_CASE_COVER_PHYSICAL_REVIEW.md) |

[原人工验收清单](../../editorial/foundations/AUTHOR_HUMAN_LED_REPRODUCIBILITY_SIGNOFF_CHECKLIST.md)。本轮只重建指定的 S2 引理，未把确定性分段标签 D1–D4 的全部结论一并签核。
