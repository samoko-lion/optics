# Optics 仓库分析与复核导航

本地 `main` · 提交 `f623954` · 2026-12-28 · 按 [当前计划](../PLAN.md) 和最近提交判断优先级

**最值得先读的是 [硬环形光瞳主稿](../research/notes/measurement-labels/labels-and-masks/AUTHOR_CORE_EXACT_SPECTRAL_INFORMATION_DETERMINISTIC_HIT_LABEL_COUNTS.md) 第 2–3 节。** 研究问的是，两个光源即使在所有允许的位置上给出完全相同的观测概率，哪些入射光谱统计量仍一定相同？当前候选稿给出了一组可被反例检验的精确分类。独立人工证明复核和学术优先权仍待确认。弱引力透镜是研究动机，现有记录不足以支持真实设备或巡天的剪切精度承诺。

## 1. 先选对稿件

| 要回答的问题 | 关键假设 | 阅读入口 |
| --- | --- | --- |
| 什么光谱信息能从宽带成像中唯一确定？ | 已标定的硬环形光瞳，光谱与空间位置的联合分布未知 | [v223 主稿](../research/notes/measurement-labels/labels-and-masks/AUTHOR_CORE_EXACT_SPECTRAL_INFORMATION_DETERMINISTIC_HIT_LABEL_COUNTS.md) · [数学补充](../research/notes/measurement-labels/labels-and-masks/AUTHOR_MATHEMATICAL_SUPPLEMENT_EXACT_DETERMINISTIC_LABEL_COUNTS.md) · [双阈值原文](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART.md) |
| 为同时辨识三次矩和对数矩，最少还需多少种记录？ | 同一硬环系统，真实命中后按光谱互斥分类，分类不改变空间响应 | [v235 配套稿](../research/notes/measurement-labels/labels-and-masks/AUTHOR_COMPANION_ANALYTIC_AND_FINITE_STEP_EXACT_SPECTRAL_HIT_LABEL_MINIMA.md) 第 3、6、7 节 |
| 哪种加权形状可以确定？ | 透明圆孔 Airy 成像，入射光谱、透过率和色位移已知 | [中文概述](../research/notes/general/foundations/AUTHOR_TWO_MANUSCRIPTS_EXECUTIVE_SUMMARY_ZH.md) · [协方差主稿](../research/manuscripts/CONTINUUM_TARGET_CANDIDATE_MANUSCRIPT_REVISED.md) · [解析标签稿](../research/manuscripts/COMPANION_ANALYTIC_MASKS_CANDIDATE_MANUSCRIPT_REVISED.md) |

当前硬环主稿和配套稿在 `research/notes/measurement-labels/labels-and-masks/`。只看 `research/manuscripts/` 的 13 份候选稿与证明稿会错过它们。旧 Airy 路线讨论的目标是光学模糊前的中心协方差。该路线已给定入射光谱，直接套用其前提会把新路线要推断的纯谱统计量提前给定。

## 2. 候选结果具体说了什么

在硬环模型中，遮挡比为 ρ，截止空间频率的倒数 s 落在已知正区间 [L,S]，记 B = S/L。光源空间支撑紧且有内部，增益为一，无色位移。每次真实入射只产生一次命中或漏失。已知量是已配准方形窗口在二维开放平移区域上的**精确概率场**。

对连续权重 f，目标量是入射平均 E[f(s)]。按[主定理第 1、5 节](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART.md)，可辨识权重恰由下列适用行的线性组合构成。

| 权重 | 可辨识条件 | 解释 |
| --- | --- | --- |
| 1 和 s | 始终保留 | 总质量来自单位入射约束，线性矩由光学场提取 |
| s³ | B < 1/ρ | 等号时已存在同观测、不同三次矩的候选反例 |
| log(s/s₀) | B < (1+ρ)/(1−ρ) | s₀ 是固定正参考值，等号时失去对数矩 |

**例如 ρ = 1/2 时，两个阈值分别为 2 和 3。** B 从 2 增到 3 之前，三次矩已经无法唯一确定，对数矩仍可确定。到 B = 3 时只剩 1 和 s。这个例子说明，在同一模型下，能否回答问题取决于选定的目标。

可以把判据用在更直观的测光问题上。按[仓库的测光讨论](../research/literature/general/SCIENCE_PRIMARY_PURE_SPECTRAL_STANDARD_BAND_FLUX_MOTIVATION.md)，若 s 与波长成正比，单光子平均能量与 E[1/s] 成正比。1/s 在非退化区间上不属于上述四个函数的线性张成空间。因此**若候选定理成立**，即使两个阈值都满足，普通观测仍不能在这一光源类上唯一确定平均能量。已知光谱族、不同响应与额外观测需要另行分析。

### 增加标签会怎样

[配套稿第 7 节](../research/notes/measurement-labels/labels-and-masks/AUTHOR_COMPANION_ANALYTIC_AND_FINITE_STEP_EXACT_SPECTRAL_HIT_LABEL_MINIMA.md)给出两组可直接代入阈值的例子。计数只包括新增的命中类别，剩余命中和共同漏失单独保留。

| 遮挡比 ρ | 带宽比 B | 有限分段的确定性标签 | 解析概率标签 |
| --- | --- | --- | --- |
| 1/2 | 7/2 | 1 | 2 |
| 3/4 | 2 | 2 | 1 |

两种设计各有占优区间。解析类在两个阈值中较大者的等号处一般只确定需要 1 至 2 个附加标签。允许任意可测标签后，宽带情形的完整最小值也仍有开放部分。标签数不能直接换算成光子数、曝光次数或硬件成本。

## 3. 证明复核从哪里开始

[人审清单](../research/reviews/general/editorial/foundations/AUTHOR_HUMAN_LED_REPRODUCIBILITY_SIGNOFF_CHECKLIST.md)列出 O1–O3、D1–D4 和 A1–A7 共 14 项。下表编号沿用清单。[数学补充](../research/notes/measurement-labels/labels-and-masks/AUTHOR_MATHEMATICAL_SUPPLEMENT_EXACT_DETERMINISTIC_LABEL_COUNTS.md)附录 A 有另一套编号，应按正文含义对应。原稿中保留了早期“待复核”措辞，[状态说明](../research/notes/general/foundations/AUTHOR_20261226_RESEARCH_PRIORITY_AND_O1_REVIEW_STATUS.md)和[旧文件名对照](../research/notes/general/foundations/AUTHOR_20261226_COLD_READER_O1_O3_NESTED_NAVIGATION.md)可用于查找后续代理复核记录。

**优先核对 O3 的两个临界等号。** 严格分离条件失效，只能说明原有恢复方法失去依据。要断言某个量不能辨识，仍需在相同闭谱带内构造两组非负、单位质量、所有观测概率相同且该量不同的光源。两组反例还要分别保留另一个矩，才能排除三次和对数的组合意外保留信息。

| 编号 | 要独立重建的步骤 | 证明及配对审阅 |
| --- | --- | --- |
| O1 | 核对光瞳归一化、实际截断、单位入射和观测定义。 | [原文](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART_PHYSICAL_REVIEW.md) |
| O2 | 从同一方形窗口的概率场推导分量。确认解析延拓没有引入额外观测。 | [三次矩](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_STRICT_SEPARATOR_INCIDENT_CUBIC_SCALAR_OBSERVABILITY.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_STRICT_SEPARATOR_INCIDENT_CUBIC_SCALAR_OBSERVABILITY_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_STRICT_SEPARATOR_INCIDENT_CUBIC_SCALAR_OBSERVABILITY_PHYSICAL_REVIEW.md)<br>[对数矩](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_STRICT_CROSS_COLLAR_AND_CUBIC_ORTHOGONALITY.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_STRICT_CROSS_COLLAR_AND_CUBIC_ORTHOGONALITY_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_STRICT_CROSS_COLLAR_AND_CUBIC_ORTHOGONALITY_PHYSICAL_REVIEW.md) |
| O3 | 核对弱微分方程在实际截断边界处也成立，能排除四维空间外的连续权重。 | [微分算子](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_STEP_ACTUAL_WEAK_DFINITE_ANNIHILATOR_RAW_SPECTRAL_ALIAS.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_STEP_ACTUAL_WEAK_DFINITE_ANNIHILATOR_RAW_SPECTRAL_ALIAS_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_STEP_ACTUAL_WEAK_DFINITE_ANNIHILATOR_RAW_SPECTRAL_ALIAS_PHYSICAL_REVIEW.md) |
| O3 | 逐项验证端点通量、另一矩不变、非负性及总质量。保留谱边缘的变化。 | [三次矩接触](../research/theory/annular-pupil/spectral-statistics/SCIENCE_ANNULAR_TOUCHING_ENDPOINT_FLUX_CUBIC_ALIAS.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_ANNULAR_TOUCHING_ENDPOINT_FLUX_CUBIC_ALIAS_INDEPENDENT_REDTEAM_AUDIT.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_ANNULAR_TOUCHING_ENDPOINT_FLUX_CUBIC_ALIAS_INDEPENDENT_PHYSICAL_AUDIT.md)<br>[对数矩接触](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_LOG_CROSS_TOUCHING_EXACT_POSITIVE_ALIAS.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_LOG_CROSS_TOUCHING_EXACT_POSITIVE_ALIAS_INDEPENDENT_REDTEAM_AUDIT.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_LOG_CROSS_TOUCHING_EXACT_POSITIVE_ALIAS_INDEPENDENT_PHYSICAL_AUDIT.md)<br>[对数矩推论](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_CROSS_CONTACT_OVERLAP_ACTUAL_ALIAS.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_CROSS_CONTACT_OVERLAP_ACTUAL_ALIAS_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_CROSS_CONTACT_OVERLAP_ACTUAL_ALIAS_PHYSICAL_REVIEW.md) |
| D1 | 分离区间的三次矩。区分连续区间与孤立点，核对接触处的密度反例。 | [原文1](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_TWO_NARROW_CLOSED_ISLANDS_EXACT_CUBIC_AND_SINGLETON.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_TWO_NARROW_CLOSED_ISLANDS_EXACT_CUBIC_AND_SINGLETON_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_TWO_NARROW_CLOSED_ISLANDS_EXACT_CUBIC_AND_SINGLETON_PHYSICAL_REVIEW.md)<br>[原文2](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_INTERVALS_EXACT_CUBIC_AND_EXPOSED_SINGLETON_CHAINS.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_INTERVALS_EXACT_CUBIC_AND_EXPOSED_SINGLETON_CHAINS_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_INTERVALS_EXACT_CUBIC_AND_EXPOSED_SINGLETON_CHAINS_PHYSICAL_REVIEW.md) |
| D2 | 逐段提取对数矩。每个谱段都须满足各自的严格条件。 | [原文](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_SPECTRAL_ISLANDS_EXACT_LOG_CLASSIFIER_AND_JOINT.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_SPECTRAL_ISLANDS_EXACT_LOG_CLASSIFIER_AND_JOINT_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_SPECTRAL_ISLANDS_EXACT_LOG_CLASSIFIER_AND_JOINT_PHYSICAL_REVIEW.md) |
| D3 | 二分类宽度界。检查同标签区间的闭包、接缝归属和阈值等号。 | [原文1](../research/theory/annular-pupil/foundations/SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_JOINT_SHARP_NECESSARY_WIDTH.md) · [数学](../research/reviews/annular-pupil/mathematical/foundations/SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_JOINT_SHARP_NECESSARY_WIDTH_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/foundations/SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_JOINT_SHARP_NECESSARY_WIDTH_PHYSICAL_REVIEW.md)<br>[原文2](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_SHARP_JOINT_CUBIC_LOG_WIDTH_THRESHOLD.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_SHARP_JOINT_CUBIC_LOG_WIDTH_THRESHOLD_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_SHARP_JOINT_CUBIC_LOG_WIDTH_THRESHOLD_PHYSICAL_REVIEW.md)<br>[原文3](../research/theory/annular-pupil/labels-and-masks/SCIENCE_HARD_ANNULUS_DETERMINISTIC_STEP_LABEL_MINIMUM_CONCISE_FINITE_ISLAND_PROOF.md) · [数学](../research/reviews/annular-pupil/mathematical/labels-and-masks/SCIENCE_HARD_ANNULUS_DETERMINISTIC_STEP_LABEL_MINIMUM_CONCISE_FINITE_ISLAND_PROOF_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/labels-and-masks/SCIENCE_HARD_ANNULUS_DETERMINISTIC_STEP_LABEL_MINIMUM_CONCISE_FINITE_ISLAND_PROOF_PHYSICAL_REVIEW.md) |
| D4 | 三色循环构造。验证两个附加标签足够且计数一致。 | [原文](../research/theory/annular-pupil/foundations/SCIENCE_HARD_ANNULUS_THREE_CYCLIC_COLORS_EXACT_DETERMINISTIC_STEP_0_1_2_MIN.md) · [数学](../research/reviews/annular-pupil/mathematical/foundations/SCIENCE_HARD_ANNULUS_THREE_CYCLIC_COLORS_EXACT_DETERMINISTIC_STEP_0_1_2_MIN_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/foundations/SCIENCE_HARD_ANNULUS_THREE_CYCLIC_COLORS_EXACT_DETERMINISTIC_STEP_0_1_2_MIN_PHYSICAL_REVIEW.md) |
| A1 | 一般解析标签。验证独立性和三次矩确实发生变化。 | [原文](../research/theory/annular-pupil/labels-and-masks/SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_SINGLE_MASK_CUBIC_CLEAR_OVERLAP_ALIAS.md) · [数学](../research/reviews/annular-pupil/mathematical/labels-and-masks/SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_SINGLE_MASK_CUBIC_CLEAR_OVERLAP_ALIAS_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/labels-and-masks/SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_SINGLE_MASK_CUBIC_CLEAR_OVERLAP_ALIAS_PHYSICAL_REVIEW.md) |
| A2 | 分母含对数项。检查乘子变换前后的对数矩差异。 | [原文](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_V4_RATIO_LOG_DENOMINATOR_STRICT_CROSS_LOG_ALIAS.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_V4_RATIO_LOG_DENOMINATOR_STRICT_CROSS_LOG_ALIAS_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_V4_RATIO_LOG_DENOMINATOR_STRICT_CROSS_LOG_ALIAS_PHYSICAL_REVIEW.md) |
| A3 | 共同乘子。逐点检查分母零点，避免非法除法。 | [原文](../research/theory/annular-pupil/labels-and-masks/SCIENCE_HARD_ANNULUS_FINITE_EXCLUSIVE_RATIO_MASK_FAMILY_COMMON_MULTIPLIER_LOG_ALIAS.md) · [数学](../research/reviews/annular-pupil/mathematical/labels-and-masks/SCIENCE_HARD_ANNULUS_FINITE_EXCLUSIVE_RATIO_MASK_FAMILY_COMMON_MULTIPLIER_LOG_ALIAS_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/labels-and-masks/SCIENCE_HARD_ANNULUS_FINITE_EXCLUSIVE_RATIO_MASK_FAMILY_COMMON_MULTIPLIER_LOG_ALIAS_PHYSICAL_REVIEW.md) |
| A4 | 幂函数分母。检查合流秩和实际边界通量。 | [原文](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_EXCEPTIONAL_V4_POWER_DENOMINATOR_SECOND_CONFLUENCE_CUBIC_ALIAS.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_EXCEPTIONAL_V4_POWER_DENOMINATOR_SECOND_CONFLUENCE_CUBIC_ALIAS_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_EXCEPTIONAL_V4_POWER_DENOMINATOR_SECOND_CONFLUENCE_CUBIC_ALIAS_PHYSICAL_REVIEW.md) |
| A5 | 非恒定仿射分母。核对双重严格重叠及混合分子。 | [原文](../research/theory/annular-pupil/foundations/SCIENCE_HARD_ANNULUS_V4_AFFINE_NONCONSTANT_DENOMINATOR_MIXED_NUMERATOR_STRICT_BOTH_ALIAS.md) · [数学](../research/reviews/annular-pupil/mathematical/foundations/SCIENCE_HARD_ANNULUS_V4_AFFINE_NONCONSTANT_DENOMINATOR_MIXED_NUMERATOR_STRICT_BOTH_ALIAS_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/foundations/SCIENCE_HARD_ANNULUS_V4_AFFINE_NONCONSTANT_DENOMINATOR_MIXED_NUMERATOR_STRICT_BOTH_ALIAS_PHYSICAL_REVIEW.md) |
| A6 | 常数分母。确认带线性项时完整观测仍相同。 | [原文](../research/theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_CONSTANT_DENOMINATOR_LINEAR_CUBIC_LOG_STRICT_BOTH_ALIAS.md) · [数学](../research/reviews/annular-pupil/mathematical/spectral-statistics/SCIENCE_HARD_ANNULUS_CONSTANT_DENOMINATOR_LINEAR_CUBIC_LOG_STRICT_BOTH_ALIAS_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/spectral-statistics/SCIENCE_HARD_ANNULUS_CONSTANT_DENOMINATOR_LINEAR_CUBIC_LOG_STRICT_BOTH_ALIAS_PHYSICAL_REVIEW.md) |
| A7 | 分支穷尽性和匹配标签上界。严格超阈值结果不能覆盖等号。 | [原文](../research/theory/annular-pupil/labels-and-masks/SCIENCE_HARD_ANNULUS_ANALYTIC_HIT_LABEL_EXACT_MINIMUM_STRICT_CASE_COVER.md) · [数学](../research/reviews/annular-pupil/mathematical/labels-and-masks/SCIENCE_HARD_ANNULUS_ANALYTIC_HIT_LABEL_EXACT_MINIMUM_STRICT_CASE_COVER_MATH_REVIEW.md) · [物理](../research/reviews/annular-pupil/physical/labels-and-masks/SCIENCE_HARD_ANNULUS_ANALYTIC_HIT_LABEL_EXACT_MINIMUM_STRICT_CASE_COVER_PHYSICAL_REVIEW.md) |

**复核记录建议**　对每项写明版本、章节或公式、独立推导、模型假设、复核者和日期。能复现则记 PASS，发现需修补之处记 REPAIR，证据不足记 HOLD。以上链接只负责定位。四份关键文件中提到的 39 个不同的 `SCIENCE_*.md` 或 `AUTHOR_*.md` 完整文件名均能在本地唯一定位。文件存在与每条推导成立是两项独立判断。

## 4. 仓库与复现检查

| 核查范围 | 本次结果 |
| --- | --- |
| Git 与内容 | 3,029 个跟踪文件，含 2,461 个 Markdown。研究区内有 833 份理论材料、1,120 份复核、287 份作者记录、58 份文献材料，均按根目录口径排除各区入口页。最近 9 个提交集中于文献比较及导航。 |
| 静态解析 | Python 3.14.3 成功解析 52 个 Python 文件和 26 个 JSON 文件。42 个 Python 文件属于研究区，另有 9 个恢复工具和 1 个归档工具。未验证运行依赖或科研数值。 |
| 运行收据 | [五项代数核查](../research/reproducibility/author_arithmetic_check/README_REPRODUCE_FIVE_EXACT_FIXTURES.md)和[两处频率的傅里叶算例](../research/reproducibility/author_arithmetic_check/ANNULAR_TOUCHING_TINY_FOURIER_ILLUSTRATION_ACTUAL_RUN_RECEIPT.md)共 6 个脚本，其 Git 版本的 SHA-256 均匹配相应收据。算例输出 JSON 的 Git 版本也与收据一致。两点数值核对不能证明全部频率上相等。 |
| 历史回放 | 8 个历史脚本引用 `/tmp/` 下的文件。[Gaia 阶段 380](../research/reproducibility/previous-runs/legacy_public_replay/optics_gaia_stage380_fit.py)读取阶段 378 的光谱，[无狭缝阶段 390](../research/reproducibility/previous-runs/legacy_public_replay/optics_slitless_stage390_alloc.py)依赖先前的训练数组。要复跑这些脚本，先核对外部输入和依赖版本。 |
| 搬迁记录 | [文件映射表](FILE_MAP.tsv)的 2,570 个目标路径均存在。扣除换行差异，仅测光文献笔记与迁移时摘要不同，已从 Git 历史确认其后有三次补充。该表记录搬迁时点。 |
| 备份 | 在内存中验证 v240–v248 共 9 份快照的 415 个分块、整包 SHA-256、ZIP 完整性和成员清单，全部通过。[出处台账](provenance/RECOVERY_LEDGER.md)仍列有缺失的 Stage358 原包及早期完整历史。 |

**基线检出时的换行差异可能造成校验误报。** 这 6 个脚本的工作区副本均为 CRLF，Git 中均为 LF。例如 `verify_annular_threshold_fraction.py` 的工作区长度为 8,822 字节，Git 和收据为 8,558 字节。应从指定提交按原始字节读取文件并核验哈希，保留工作区原状。更改文本规范前应单独评估既有收据。

### 已定位的 7 处旧路径

在根目录 README、PLAN 和研究区的 940 处常规本地 `.md` 内联引用中，以下 7 处按当前相对路径无法打开。目标材料仍在。扫描范围不含外网链接、锚点和纯文本引用。

| 来源和行号 | 现有目标 | 当前目录 |
| --- | --- | --- |
| [README.md](../research/early-projects/README.md) 第 5 行 | [2026 年 12 月 21 日进度](../research/early-projects/2026-12-21/README.md) | `research/early-projects/2026-12-21/` |
| [README.md](../research/early-projects/README.md) 第 6 行 | [早期里程碑](../research/early-projects/milestone-01/README.md) | `research/early-projects/milestone-01/` |
| [SYMBOLIC_PROOF_TESTS.md](../research/reproducibility/author_arithmetic_check/SYMBOLIC_PROOF_TESTS.md) 第 13 行 | [联合射线的单射性](../research/theory/general/foundations/SCIENCE_UNIFORM_S_D23_UNIFORM_CUTOFF_D25_EXACT_COMBINED_RAYS.md) | `research/theory/general/foundations/` |
| [SYMBOLIC_PROOF_TESTS.md](../research/reproducibility/author_arithmetic_check/SYMBOLIC_PROOF_TESTS.md) 第 13 行 | [边界同律反例](../research/theory/source-targets/shape-and-targets/SCIENCE_UNIFORM_BOUNDARY_D24_D26_FULL_SOURCE_ALIAS_SAME_SHEAR.md) | `research/theory/source-targets/shape-and-targets/` |
| [SYMBOLIC_PROOF_TESTS.md](../research/reproducibility/author_arithmetic_check/SYMBOLIC_PROOF_TESTS.md) 第 13 行 | [边界反例的剪切保持](../research/theory/source-targets/shape-and-targets/SCIENCE_UNIFORM_BOUNDARY_D24_D26_ALL_ALIASES_PRESERVE_TRUE_SHEAR.md) | `research/theory/source-targets/shape-and-targets/` |
| [SYMBOLIC_PROOF_TESTS.md](../research/reproducibility/author_arithmetic_check/SYMBOLIC_PROOF_TESTS.md) 第 13 行 | [仿射标签反例](../research/theory/measurement-labels/labels-and-masks/SCIENCE_AFFINE_TAG_UNIFORM_D25_D27_ALIAS_AND_MONODROMY.md) | `research/theory/measurement-labels/labels-and-masks/` |
| [SYMBOLIC_PROOF_TESTS.md](../research/reproducibility/author_arithmetic_check/SYMBOLIC_PROOF_TESTS.md) 第 13 行 | [仿射透过率](../research/theory/calibration/calibration/SCIENCE_AFFINE_THROUGHPUT_EXACT_SHAPE_AND_TARGET_WEIGHT_SPLIT.md) | `research/theory/calibration/calibration/` |

## 5. 建议的下一步

1. **锁定当前提交，先独立复核 O1–O3。** 从[双阈值复核指南](../research/notes/annular-pupil/foundations/AUTHOR_HARD_ANNULUS_CONTINUOUS_PHASE_CHART_PROOF_REPRODUCTION_CHECKLIST.md)第 4 节检查等号反例，确认两个方向都成立后再判断 D 和 A 的最小标签数。
2. **同时缩小优先权问题。** [邻近数学研究](../research/literature/AUTHOR_20261227_ADDITIVE_DECONVOLUTION_AND_LIFT_ZONOID_PRIOR_SCOPE.md)和[最近三次测光补记](../research/literature/general/SCIENCE_PRIMARY_PURE_SPECTRAL_STANDARD_BAND_FLUX_MOTIVATION.md)已记录多项相关先例。应逐篇比较是否使用同一光学核、允许任意位置与光谱相关、观测同一概率场，并给出同一连续权重的充要分类。未搜到等价结果不能证明首创。
3. **改善入口和复现说明。** 在根目录并列链接 v223 主稿、数学补充、v235 配套稿与人审清单。旧归档可通过旁注或对照表纠正路径。将可独立核验的算术记录与依赖外部数据的旧脚本分列，保留历史收据及快照。

---

本报告基于本地提交 `f6239547d4ef5629701d1f3223460b386cacdadb7699f770fe40ed6b29d97a12`。此次归档已将本地链接转换为仓库相对路径。分析覆盖主要文稿和指定证据链，未逐篇审定全部理论和复核记录，未运行仓库科研代码，未独立核验外部文献，未改动仓库。
