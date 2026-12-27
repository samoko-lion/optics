# Optics 的理论优先权核查

**结论**　截至 2026-12-28，本轮核到的原始文献已覆盖混合模型中部分泛函的辨识、按频率截止逐层分离、用伴随微分算子构造同观测分布，以及光谱权重的直接测量和互补分光。最值得保留的候选贡献是**给定硬环形光瞳和任意光谱–位置联合分布时，连续纯谱权重的精确分类、两个临界等号的独立反例，以及在同一观测模型下两类标签各自的最小数**。尚未查到可以直接推出这三项具体结论的原始定理。学术首创性仍未确认。

本报告按本地 `main` 的 `f623954` 评估。点击[主稿 §2–3](../../notes/measurement-labels/labels-and-masks/AUTHOR_CORE_EXACT_SPECTRAL_INFORMATION_DETERMINISTIC_HIT_LABEL_COUNTS.md)、[数学补充 §S1–S4](../../notes/measurement-labels/labels-and-masks/AUTHOR_MATHEMATICAL_SUPPLEMENT_EXACT_DETERMINISTIC_LABEL_COUNTS.md)、[配套稿 §3–7](../../notes/measurement-labels/labels-and-masks/AUTHOR_COMPANION_ANALYTIC_AND_FINITE_STEP_EXACT_SPECTRAL_HIT_LABEL_MINIMA.md) 可回查该工作区。文中的 O、D、A 对应[人工复核清单](../../reviews/general/editorial/foundations/AUTHOR_HUMAN_LED_REPRODUCIBILITY_SIGNOFF_CHECKLIST.md)。这里比较的是已有工作与候选命题之间的逻辑关系，未对仓库全部证明作数学验收。

[22 条 BibTeX 文献](Optics-prior-art.bib)

## 一、结论逐项比较

固定遮挡比 0 < ρ < 1。s 是截止空间频率的倒数，位于非退化正区间 [L,S]。记 W = log(S/L)，d = −log ρ，b = log[(1+ρ)/(1−ρ)]，w₀ = min(d,b)，w₁ = max(d,b)，D = d+w₀。位置限于有内部的固定紧集，光谱边缘未知，可与位置任意相关。单位增益、零色位移，观测为同一已配准方形窗口在二维开集上的精确命中概率和互补漏失概率。标签仅在实际命中后按颜色互斥分配，给定颜色时空间响应相同。

| 项目 | 仓库候选命题 | 先例已覆盖 | 最需要单独证成的部分 |
| --- | --- | --- | --- |
| O · v178 | 可辨识的连续纯谱线性权重由 1、s，加上 W < d 时的 s³ 和 W < b 时的 log(s/s₀) 张成 | 线性泛函在相同观测下保持不变的定义、正向光学核、一般微分方程障碍和有限混合的频域分离 | 空间与光谱任意相关时的充分性和必要性。W = d、W = b 时分别须有正概率反例，改变一个特殊矩且保持另一个 |
| D · v215/219 | 同时确定三次矩、对数矩所需的附加有限分段确定性标签数，在 W < w₀、w₀ ≤ W < D、W ≥ D 时分别为 0、1、2 | 区间着色、循环构造、有限谱段观测和光谱分流 | 一次固定观测下的临界宽度 D，等号即失败。每类可含多个分离谱段，仍需从真实图像推断其矩 |
| A · v231 | 连通谱带内部实解析的概率标签，在 W < w₀、w₀ ≤ W < w₁、W > w₁ 时分别需 0、1、2 个 | 直接匹配滤光权重、互补分光、解析函数的 Wronskian 独立性判据 | W > w₁ 时，对每个合法单标签都能构造一对完整类别概率场相同、目标至少一项不同的正源。源对允许依赖标签 |

**边界**　A 在 W = w₁ 时一般只知道 1 至 2 个。d = b 时中间区间为空，公共等号仍属未决情形。v233 只覆盖带有额外端点和非退化条件的子类。对任意可测标签，两个受限类的下界均不能直接通用。附加标签数不计剩余命中和共同漏失，也不能解释成曝光或硬件数量。

## 二、对优先权影响最大的四项比对

### 1. Armstrong 已明确提出“同观测下不变的线性泛函”

Gerald Andrew Armstrong 的博士论文 [A Characterization of Strongly Identifiable Linear Functionals of Mixing Distributions](https://www.academia.edu/75272621/A_Characterization_of_Strongly_Identifiable_Linear_Functionals_of_Mixing_Distributions) 题名页标为 Oregon State University，1974 年 6 月，摘要页注明 1973 年 8 月 2 日陈述。此次读到原论文的第三方 OCR 文本，尚未取得校方稳定馆藏链接，数学符号宜回查扫描页。

- 第 II 章定义 2.1、式 (2.15) 以相同混合分布下泛函取值相同定义弱辨识。这与主稿讨论的逻辑问题高度重合。
- 定义 2.2 另加连续性，命题 2.2 在有限样本空间条件下联系强弱辨识，定理 2.1 讨论强辨识泛函的表示。Optics 每个位置只有命中、漏失两种结果，但给出的是整个开集上的概率函数，不能据此套用有限样本空间结论。
- 第 III 章第 43–47 页，式 (3.29)–(3.39)，考察位置和尺度均可变的均匀分布混合，给出混合分布不唯一的例子及仍能确定的混合矩。这比仅讨论固定参数的二项混合更接近本项目。核、目标和观测空间有区别，原文这些段落没有给出硬环光瞳的纯尺度双阈值。

**对写作的影响**　“完整源分布不可辨识时，仍能辨识某些线性泛函”已有直接历史先例。建议将这篇论文放在主稿第一节，随后再提出硬环核的精确分类问题。

### 2. 有限带限混合已有按截止区间分离的证明

Holzmann、Munk 与 Gneiting 的 [2006 年论文](https://doi.org/10.1111/j.1467-9469.2006.00505.x) 及[可读原稿](https://www.academia.edu/14726282/Identifiability_of_Finite_Mixtures_of_Elliptical_Distributions) 中，Example 5 和文末对应证明讨论带限椭圆分布。在所述维数与特征生成函数条件下，有限位置–散布混合可以辨识。证明在一个仅最小尺度组仍有贡献的频率区间上消去共同因子，再借指数函数解析性扩展等式。

这与 O2 及 D2 从频率区间提取分量的论证方法相近。该先例依靠有限混合支撑。任意联合源可以在每个连续谱段内都有质量。即使将光谱确定性地分成有限个区间，每个区间仍可含连续分布。**有限个标签不等于有限个原子。** 不能以这篇论文代替[补充 §S1.2 的有限谱段对数矩引理](../../notes/measurement-labels/labels-and-masks/AUTHOR_MATHEMATICAL_SUPPLEMENT_EXACT_DETERMINISTIC_LABEL_COUNTS.md)。

### 3. 微分算子构造同律正源已有直接一般方法

Le、Bariletto、Rinaldo 与 Ho 的 [2026 年 8 月 9 日预印本](https://arxiv.org/html/2608.08597v1) §4.1 定理 1 及附录证明第 1–4 步，在核满足非平凡参数偏微分方程、基准混合密度在内球上有正下界等条件下，利用形式伴随产生紧支撑扰动，证明观测不变、总质量为零，并控制扰动后密度非负。

**与 O3 的关系**　从该证明的分部积分可直接看出，若某个目标对允许的伴随扰动配对非零，它便不能由观测唯一确定。这是本次对证明的推论。要把它用于 Optics，仍需核实真实截断光学核的方程、界面残项和适用的弱导数条件。[O3 原文 §3–4](../../theory/annular-pupil/spectral-statistics/SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART.md) 的具体任务是得到零频算子中与 E²(E−1)(E−3) 成比例的项，其中 E = s∂ₛ，再处理内点方程无法决定的两个接触等号。仅证明存在某个不同混合分布，不能说明它改变了指定的三次矩或对数矩。

### 4. 光谱匹配滤光和互补分流已有直接器件先例

[Nelson 等，1998](https://doi.org/10.1021/ac970791w) 的原文摘要已讨论用配对滤光片实现回归权重计算。[Myrick 等，2002](https://www.sciencedirect.com/science/article/abs/pii/S0924203101001606) 的引言末段及图 1 对应的结果段进一步给出单元件分光方案，分别接收透射和反射光。此次看到后者的出版社公开正文段落，未把全文未公开的内容当作已核实。

[Torrado、Dvornikov 与 Gratton，2021](https://escholarship.org/content/qt182730b9/qt182730b9.pdf?v=lg#page=8) §4.2–4.4、式 (5)、(8) 将归一化滤光响应写成光谱加权积分，讨论理想互补条件下一片滤光片加总强度的方案。[Wang 等，2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10162951/pdf/#page=12) 图 1 和方法式 (3)–(7) 则通过正弦、余弦两组透射与反射通道求取归一化分量。后者本次依据原始 PDF 的索引段落，PMC 正文重开遇到验证页。

**对 A 的影响**　[配套稿 §4.1](../../notes/measurement-labels/labels-and-masks/AUTHOR_COMPANION_ANALYTIC_AND_FINITE_STEP_EXACT_SPECTRAL_HIT_LABEL_MINIMA.md) 把目标权重仿射缩放到合法概率区间，这一步已有直接数学与光学背景。论文应解释为何能从标签图像推断真实入射子质量，并把重点放到 §4.2 以后的普遍下界。一个标签给出随位置变化的整个函数，只数通道数量或总强度无法排除一个解析标签同时恢复两个目标。

## 三、一个可以手算的判别例子

**为什么 D 没有被经典双距离着色直接解决？** [Eggleton、Erdős 与 Skilton，1985](https://doi.org/10.1016/0095-8956%2885%2990039-5) 研究实线的距离着色。[原文第 95 页定理 10](https://combinatorica.hu/~p_erdos/1985-09.pdf#page=10) 对互素且奇偶性相反的两个整数距离给出三色结果。本次核到该页的原始 PDF 索引文本。下面是本次为区分两个命题所作的推导，光学部分以仓库的引理成立为前提。

1. 选取 d = 2b 的遮挡比。这样的 ρ 存在，因为 ρ 从 0 增到 1 时，d 从无穷严格下降到 0，2b 从 0 严格上升至无穷。取 W = 5b/2。
2. 若要求同色点之间既不能相距 b，也不能相距 d，那么任取 0 < t < b/2，三个点 t、t+b、t+2b 互为禁距，至少需要三种颜色。这个论证在有限区间内已成立。
3. 对仓库的观测，在 [0,W] 上等分四段，每段宽 5b/8，按甲乙甲乙交替，接缝只归入一段。每种颜色的最小覆盖区间宽 15b/8 < d，因此按三次矩充分条件可提取该类的三次矩。每个单独谱段宽 5b/8 < b，按[补充引理 S2 和 §S3](../../notes/measurement-labels/labels-and-masks/AUTHOR_MATHEMATICAL_SUPPLEMENT_EXACT_DETERMINISTIC_LABEL_COUNTS.md) 可提取每类的对数矩。两类的未归一化矩相加即得目标。
4. 这里 w₁ = 2b < W < D = 3b。按候选结果，确定性设计只需一个附加标签，即两种命中颜色。解析类需两个附加标签。

这个例子直接指出差别。对数矩可以由多个分离的窄谱段逐段提取，允许部分相距 b 的点同色。若把同时避开 b 和 d 当成必要条件，会把本例的确定性标签数多算一个。它同时说明**引理 S2 是区分光学结果与组合学先例的关键证明之一**。此例没有独立证明引理 S2，也没有证明 D 的必要性。

## 四、其他最接近的原始来源

| 文献与本次核读位置 | 已有结果如何限制贡献表述 |
| --- | --- |
| [O’Neill，1956，原文摘要](https://opg.optica.org/josa/abstract.cfm?uri=josa-46-4-285)及[同年勘误](https://opg.optica.org/josa/abstract.cfm?uri=josa-46-12-1096_1)，[Subbarao，1990，摘要](https://pubmed.ncbi.nlm.nih.gov/20556146/) | 环形孔径的正向传递函数、遮挡比依赖和多色照明的传递函数已有历史工作。本次只以公开摘要和勘误书目为直接依据。 |
| [Frieden，1967，摘要和表 1](https://opg.optica.org/josa/abstract.cfm?uri=josa-57-8-1013) | 表 1 分开列出空间物体重建、常规光谱仪和傅里叶光谱仪。仓库[历史核读记录](../../reviews/general/editorial/foundations/AUTHOR_PRIMARY_FRIEDEN_ONEILL_SUPPLIED_PAGE_READBACK.md)另指出 §III 式 (3.1) 使用频率相关的互谱相干信息。若此记录准确，它与单个已对光谱积分的强度场有实质差异。 |
| [Bonaque-González 等，2025 预印本](https://doi.org/10.21203/rs.3.rs-6622359/v1) §1–2，[期刊条目](https://doi.org/10.1051/0004-6361/202557434) | 原预印本研究点状恒星、普朗克谱族和单帧衍射图样中的温度信息。单张宽带图像能提供光谱信息这一宽泛观点已有应用。期刊版未逐式重查。 |
| [Langker 等，2026-10-30 预印本](https://arxiv.org/html/2610.41092v1) §2.1 命题 1、推论 1，式 (7)–(15) | 已知缩放点扩散函数时，未知一维谱在对数坐标下形成卷积，并有透明圆孔的 Mellin 传递函数。对任意位置–光谱相关的扩展源，各波长空间形态不能提出积分号。使用 log 坐标本身不等于证明对数矩的临界条件。 |
| [Lee 等，2019，作者版](https://arxiv.org/pdf/1807.07211#page=3) §2 式 (9)–(15) | 多次观测中变化的色折射与 PSF 提供额外信息，并采用有限子带近似。不能据此把多个观测状态当成一个固定光学算子。 |
| [Kamath、Meyers 与 Burchat，2020，作者版](https://arxiv.org/pdf/1907.04459#page=6) 图 2、式 (17) | 匹配未剪切的观测图像及总体光谱后，施加相同剪切仍可导致不同的测量响应。这是弱透镜动机的重要先例。因总体光谱相同，该例本身不能改变纯谱矩。 |
| [Nguyen 与 Nguyen，2026-11-22 预印本](https://arxiv.org/html/2611.29836v1) 引理 3.1、定理 3.1–3.2 | 高斯位置–尺度混合已有尺度空隙分离和按尺度投影连通分量归约的结果。核的频域结构、源类和全分布唯一性目标均不同。 |
| [Escanciano，作者版](https://arxiv.org/html/1609.06421) 假设 1、定理 4.1 | 该文在其线性化与可行性假设下以伴随值域及其闭包区分正则、非正则和不可辨识。不能把仓库的精确辨识直接转成有限样本稳定性。 |
| [Zhu 与 Finlayson，2020](https://www.mdpi.com/1424-8220/20/23/6882) §2.2 与 [Heinosaari 等，作者版](https://arxiv.org/html/1109.5478) 命题 1 | 直接光谱响应的线性张成、有限维自由测量的归一化结果数已有理论。这里固定空间光学核，标签只能乘以光谱函数，且每类记录完整空间场。 |
| [Bostan 与 Dumas，2010](https://specfun.inria.fr/bostan/publications/BoDu09.pdf) 定理 1 | 解析函数线性独立可由 Wronskian 不恒为零判别。A 的特定贡献仍需覆盖退化关系并从中得到真实的非负同律光源。 |

## 五、核查边界和引用处理

- **时间顺序。** 本地可见的当前分支从 2026-12-26 的初始化提交开始，历史材料带有更早的内部日期。上列三篇 2026 年预印本的 v1 各自早于这条分支的起点。私有提交或材料日期只能辅助确认内部时间线，本次没有确认 Optics 的首次公开披露日。预印本与同行评审论文分别标记。
- **原件层级。** [v235 配套稿参考文献后](../../notes/measurement-labels/labels-and-masks/AUTHOR_COMPANION_ANALYTIC_AND_FINITE_STEP_EXACT_SPECTRAL_HIT_LABEL_MINIMA.md)及[早期引用表](../../notes/calibration/calibration/AUTHOR_COMPANION_PRIMARY_CITATION_REFERENCE_TABLE.md)保留了旧的访问状态。[v240 核读记录](../../reviews/general/editorial/foundations/AUTHOR_PRIMARY_FRIEDEN_ONEILL_SUPPLIED_PAGE_READBACK.md)说作者已提供并核读 Frieden 全文和 O’Neill 勘误，后者涉及原式 (26) 的中间区间。此次未在本地按题名和期刊文件名找到对应 PDF，本次未能从其他来源取得这两份原件。这两条具体内容仍按历史记录转述，不能算作本次独立重读。
- **尚需追溯。** Myrick 等引向 [Bialkowski，1986](https://doi.org/10.1021/ac00125a043) 和 Ryabenko 等更早的多光谱分光研究。前者仅核到期刊题录，后者的 [1991 年书目线索](https://famous-scientists.ru/dissertation/1367)尚未落实到原文。本次不据二者判定具体定理或装置的首次提出者。
- **搜索范围。** 以仓库文献和参考文献为起点，对照期刊、作者稿、arXiv、原始 PDF 索引和学位论文文本。检索组合覆盖 annular aperture / polychromatic OTF / spectral moments，band-limited location–scale mixture / identifiable linear functionals，spectral splitting / multivariate optical computation，two-distance colouring / finite interval。专用论文检索服务本轮返回 403，改用普通网页检索与原文直读。未做付费引文库的穷尽式前向引文追踪，检索阴性不能用于证明不存在先例。
- **建议改稿。** 在主稿 §1 交代 Armstrong 的历史问题与 Langker 的点源边界，§3 标引 Holzmann 和 Le 的证明先例。配套稿 §4.1 补 Nelson、Myrick，§5 单列上面的三点判别例或等价说明。将 O3 两个等号、D 的 S2 引理、A 全部异常分支分别提交独立人审。不要把一般可测标签、实测设备性能或弱透镜校准写入已完成结论。

**建议采用的贡献表述**　“在已标定的硬环形光瞳和任意紧支撑光谱–位置联合概率模型下，我们研究完整方形窗口概率场对连续纯谱线性统计量的辨识能力。候选结果给出三次矩与对数矩的两条严格边界，并在相同观测定义下比较有限分段确定性标签和实解析概率标签的最小附加数量。解析类在较大临界值处的一般情形仍待解决。”

本次核查未运行光学代码，未改动仓库。上述例子及优先权判断属于本次分析，引用论文只对各自明确列出的结果负责。
