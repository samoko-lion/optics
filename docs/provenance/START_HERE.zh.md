# 光学研究恢复包｜阅读导航与结论索引

**这是当前证据恢复包，不是最早的完整历史 ZIP。** 原 Stage 358 档案包含 636 个研究文件及一份清单；原档案和清单仍未恢复。这里区分按历史校验值确认的原始字节、较早的完好但不完整备份、从存留记录新提取的文本，以及按证据新写的说明。索引按研究主题导航；是否随当前版本收录，以实际随包清单为准。不推算原档案的恢复比例。

## 五分钟目录

1. **有限像素：** 同像素间距的 9/225 精确对照；另读 9/41 的定额光子比较。
2. **连续光谱：** 相位和效率决定无标签时什么可恢复；已知光谱本身还不够。
3. **标签与噪声：** 平滑与不规则标签、匹配的统计上下界、圆偏振和联合标签。
4. **光学校准与源先验：** 独立点参考的代价；有限谱次数如何改变可辨识性。
5. **档案身份与实测缺口：** 哪些是旧原件，哪些是新快照，哪些仍缺失。

## 结论和边界

| 阅读主题 | 已核对的结果 | 条件与不能推出的结论 |
|---|---|---|
| **同像素间距，9 对 225** | 理想名义模型中，3×3 的完整记录有精确同律反例，两剪切相差 `W = 76545000/65128593709 ≈ 0.00117529023`；15×15 的名义同律剪切直径 小于 `6.867×10⁻⁷`。在指定共同扰动类，9 的反例仍保留，225 的较宽上界为 小于 `0.000175`。 | 同一 0.10″ 间距、中心和相位注册、轴对齐标量剪切、规定的紧支撑正径向源先验、入射归一化和两实验共有的精确匹配点投影。扰动须保留 x/y 镜像并满足 PSF 的 TV≤`5×10⁻⁸`。同律直径不是有限光子误差，也不证明 225 个像素必要。 |
| **另外计费，9 对 41** | 9 标签的标量最坏 RMSE 地板为 `W/2`，即使另给两臂同设计的点参考。固定 41 原生标签及冻结估计器，在科学和匹配点参考各计一半真实入射的理想模型下，首次达到至少 20% 最坏 RMSE 改善所需的平衡总量，名义模型的理论区间为 `[16,000,002, 3.2×10¹⁰]`，对每个固定合格镜像状态的较宽区间为 `[4,000,002, 3.2×10¹⁰]`。 | 点参考同设计、同条件定律，不是两实验复用同一观测。41 是保留标签，不是原始电子读取数、不可从 9 直接包含推出，也不等同 225 完整记录。区间不是观测到的转折点，不给物理曝光建议。 |
| **连续光谱，无标签相位/效率定理** | 对理想无遮挡圆瞳 Airy、已知连续谱 `ν`、效率 `η>0` 及随波长变化的已知有界连续像点位移 `d`，目标谱权 `τ` 所选协方差的精确可辨识判据是：`a=τ/η` 和 `ad` 的每个坐标都在由 `1` 与 `1/κ` 张成的空间。超出该空间，在相应宽源类中有正源、不同真实剪切而整场同律的反例。 | 是实际注册方孔在开放二维位移区域上的精确记录，谱密度和空间支撑有规定余量。剪切还需要目标加权下的内禀总体各向同性及正协方差。`τ=1` 是入射目标；透过率加权是裁剪前，不是以“已命中”为条件。不是任意瞳孔或任意有限位移的结论。 |
| **标签是否足够：一个明确的例子** | 令 `s=1/κ`，固定 `d=(s²,s⁴)`。在规定理想源类，一个校准得当的不规则标签可使全场精确可辨识；任意在一个有效子区间有 `C⁸` 代表的单标签仍可有全律反例；两个经设计的平滑独立标签足够。 | 这些是同一物理定义下的互斥命中类别和未命中补集。它们不是任意相位下“两个最少”的命题。不规则标签只证明精确性：给定任何预设趋零速率，可有一个依赖该速率而选定的固定理想标签，比它恢复得更慢。没有硬件实现或有限精度承诺。 |
| **匹配的有限光子尺度** | 两个明确的有界位移实验，分别为 `η=1, d=0` 无标签，以及 `κ∈[1,2], η=1/κ, h=κ−1, d=0` 的实际标记实验，在匹配先验上具有 `exp[−Θ(log n / loglog n)]` 的 RMSE 函数尺度。另有两种独立的衰减定理：同时衰减四个对比行，用 `nλ_tag²`；固定转移表、只让已知圆偏振不平衡 `m` 衰减奇行，用 `nm²`。 | `n` 是真实入射；上界可用实际独立随机位移，下界涵盖同允许范围内的因果位移策略。两种衰减不是同一个实验；有效量有界会留下正误差下界。函数尺度不匹配指数常数，不推广至任意光学相位、标签或器件。 |
| **偏振、奇偶性与联合标签** | 按同一实入射/出射端口定义的偶有理功率可保留全律歧义；允许非偶复响应或已供应圆偏振模态的实散射嵌入，可在其理想模型中恢复额外信息。逐色已知偏振比例仍不能排除位置与偏振的相关反例。若每次**命中**记录端口和圆偏振联合标签，可恢复剪切，未命中保持合并即可；固定五端口中任意三路拆分都有同律反例，而任意四路拆分都能精确辨识剪切。更强的定理：对这十个原始联合命中类别的任何固定确定性分组，九类命中加合并未命中是精确辨识的最小宽度；不超过八类均有真实全律反例。 | 全联合方案仅需已知总入射谱，不需知道两偏振各自的谱。固定分组最小性仅适用于该单位增益固定五端口、且没有独立正负偏振命中总量或额外未命中偏振标签。五种四路拆分有匹配有限光子函数尺度，不匹配常数。公告设置独立性亦重要：任意微弱的隐藏源—设置耦合可造成精确全律歧义，真实外生设置的条件计数在足够覆盖时才有统一统计保证。公告切换是另一个实验：对该固定十类联合命中模型、预先记录的二元设置列表，**五种设置**精确恢复剪切最少（10 联合命中状态，加已标记未命中共15，或未命中合并共11）；固定正分配的有限光子函数尺度也经独立复核。两设置各6/5命中类别或九个二元命中设置是恢复全部条件概率场的充分构造，共11/18个联合命中状态；不是恢复单个光子原细标签、一般编码最小或总类别仅2。若改为已知固定随机路由、每次独立私有硬币且不记录其结果、仍分开真实未命中，则同一十类原始命中固定模型的剪切精确辨识最少是四个可见命中类别；与固定确定性九类、公告五个二元设置是三个不同实验。同一固定随机路线在固定标定下也有匹配有限光子函数尺度；但四输出精确可辨识要求特殊标定关系，任意小的某些正随机路由扰动仍会重新产生真实全律剪切歧义，名义近似误差界不是精确鲁棒性。若实际正随机路由已知且要求有开放邻域的精确成功，九类才是最小（四类调谐等例外仍存在）；一个认证的固定九类已知标定邻域还有统一充分有限光子界。若实际随机路由未知、仅知道位于某个已校准九类正代码的足够小列总变差球内，源与路由同时变化可产生严格同律的真实剪切歧义，其最坏直径线性于球半径，统计误差项外另有标定误差项。这是另一模型，须与已知实际路由区分。独立付费标定可提供路由信息：已知原始命中向量满秩10能辨识整个路由；特定精确秩8标定纤维可只辨识剪切，秩≤4在允许扰动的内点不能保证剪切，且某些秩9仍失败。有独立审计的特定秩7实际数据可检验质心枢轴条件充分；某些对称源可使一阶检验失败（不是已证同律歧义）；在指定枢轴正裕量子类中实际有限科学流可做置信门槛，不能通过则拒绝该精度保证，另一特定正编码中心下秩6也有高阶枢轴或共同移位中心对称性的精确充分情形；另一特定秩5非纯混合校准纤维若观测到的带符号场通过奇阶喷流条件，亦可对特定场景精确恢复目标；同纤维在其他场景仍有歧义。一般秩5–7全先验仍未分类；固定精确秩8锚定纤维在额外条件裕量下亦有匹配的真实科学入射光子函数尺度。有限标定精度不能当精确纤维，已验证的小 Frobenius 邻域偏差作为独立误差项处理。不同编码未比较常数、效率或物理读取。另有独立付费的带符号总命中场时，仅固定两个奇端口拆分足够；如果同一次事件分组本身必须给出逐条件无偏符号总量，则在固定分组模型下须保留全部十类命中。额外观测与设置均须纳入实际记录和光子预算；联合标签数不是电子读取数。不假定免费偏振制备、匹配的真实空间/时序响应或实测光学精度。 |
| **单独付费的点参考** | 已知消色差点相位、固定全支持方孔条件及 BV 等正则储备时，独立付费点参考与科学数据有保守的对数型上界；BV 例两臂对应幂 `1/24` 和 `2/9`。另一正则纯瞳孔构造使科学记录逐色完全相同，给点数 `n_p` 单独的 RMSE 下界 `c/√(1+n_p)`。 | 这两界不匹配。另一个明确的非相干共同伸缩倾斜混合模型，在全支持方孔守卫、合格谱边和已知消色差点相位下，点参考误差有独立审计的主指数 −1/4 上下界；它不是纯瞳孔、科学误差或最佳分配的结论。在进一步限定的 d=0 普通命中/未命中或指定 η=1/κ、h=κ−1 的实际标记模型中，科学流为匹配的次幂函数尺度，点流为合格谱边 −1/4 主指数；最优总预算函数尺度的必要充分条件是 log n_s=Ω(log N)、log(1+n_p)=Ω(log N/loglog N)。若源形态本身共同伸缩，才另有两流 −1/4 的主指数。同一伸缩原型和已知倒数仿射位移允许点与科学谱完全不重叠（各自守卫），无共同原型则有精确反例。原型失配的不可消除剪切误差通常随 BL、均值或协方差偏差线性增长；真正独立的质心或相位斜率可解除部分均值歧义。仍未确定最佳有限比例、实际剂量或电子成本。需要同一实际光学状态和独立的绝对权重/近零频标定。 |
| **固定谱次数：有限维的源限制** | 同一非恒定仿射标签、固定 `d=(s²,s⁴)`、正连续有效谱下，归一化条件图像次数 ≤5 时精确可辨识。均匀 s 谱与均匀 κ 谱的完整条件源精确辨识分别到 ≤23 和 ≤25，首次源同律反例为24/26，却保持真实总体质心、协方差与剪切。**真实剪切**的精确辨识继续到24/26；次数25/27首次出现真实剪切不同的正源同律反例。这是已审计的固定均匀谱、固定非恒定仿射标签、已知理想模型的一对精确阈值。另在更窄的固定一次谱形、已知相位并满足经审计的全频域 Hermitian 半正定条件下，得到主对数斜率 −1/4 的有限光子上下界。 | 次数约束是**归一化条件形态**，不是原始逐像素光谱拟合；在该固定单标签均匀谱模型下，完整源与真实剪切的精确阈值已分别闭合；不适用于任意谱形、未校准光学或额外观测。一次谱形的速率只精确到次幂因子；固定已知相位下，最新独立复核的积分割线方法把次数五的代数型充分上界扩展至任意固定正连续有效谱；指数未优化、未与下界匹配。均匀 s 的七次、均匀 κ 的九次也已有独立审计的充分代数上界。固定均匀谱模型的精确阈值来自全部允许紧支撑源的全律论证。实际已知小斜率仿射透过率变化可让均匀入射目标的剪切阈值降一次（最后23/首次24），而具体守卫下按窗口前透过率加权的目标仍最后24/首次25。另有特定互易多项式谱权重因精确分支留数强制可除性而使阈值随次数改变；不推广到任意谱或噪声率。若真实光学效率未知，固定已知均匀入射谱的四个有符号零频矩可辨识三次及以下效率，但四次效率的实际正源与不同剪切可产生精确科学流同律；完整匹配开放点场可恢复效率，固定有限点表不一定足够（更高有限次数）。早先25/27有理转置族的限制是该族的单独结果。最新审计将固定均匀谱的目标剪切充分 RMSE 上界 C exp[−c log n/(loglog n)^2] 扩展到真实剪切精确阈值24/26；仍非匹配下界、代数速率或完整源复原的噪声率。完整源在该边界依然有精确同律反例。特定归一化源交叉喷流证明的11阶检测器为该检测器的精确最小阶数；不是实测喷流、数据数量或真实观测的最低阶数。没有真实星系普遍遵守这些次数的证据。 |

补充阅读：“开放位移和固定方孔扫描”是与有限裁剪不同的观测方式。已知理想光学下，两条固定轴扫描可用于对齐剪切，第三条规定方向可用于一般二维情形。精确连续曲线不等于有限离散位移或实际观测方案。

## 历史材料怎么读

| 身份 | 包内应如何理解 |
|---|---|
| **历史字节已认证** | 逐项对照保留的历史 SHA 或原始备份清单。精确匹配的旧代码、输出或短数据收据才可称为旧原件；完整但较早的部分压缩包也仍只是当时部分。 |
| **早期新验证快照** | 最早这批快照包括 Stage 13 WIRC 算术、Stage 338/339 AEGIS 公开元数据和统计收据、Stage 347/348/349/352 Tiny Tim 理想瞳孔代码。对存留文本新算 SHA 并保留 LF，**不**声称匹配已经缺失的旧代码文件。带取数入口、旧缓存路径和未获授权的材料不在这批快照内。 |
| **方法复原，不是旧软件** | PRISM 等保留了光学约定、校验值和失败门槛。用它们阅读或另写独立复现，不要当成旧源码、数值日志或真实实验。索引中的“已核对”分为独立推导、检查器/历史复算、公开数据产品元数据；查看各自说明，不把这三类互相替代。 |
| **仍欠缺** | 原 Stage 358 整包/清单、部分旧源码和原始输入仍缺失。本包没有独立验证足以外推的同状态波长、配准、点响应、捕获与联合误差校准；真实仪器/巡天效果仍未验证。 |

推荐读法：先读每组的模型与原始计数规则，再读同律反例和上界，最后看该结论对应的是解析证明、历史算术证书还是外部数据门槛。把公开输入标识当作核对线索，而不是自动下载或执行指令。

## 文献与范围补充

有限PSF矩的精确二阶矩恢复、谱多项式建模、离散模糊零空间、Radon矩阈值及其他混合观测的次幂函数型统计速率均有相关先例。见 [核心优先权核查](focused_shear/manuscript/AUTHOR_PRIMARY_PRIORITY_AUDIT_TARGET_IFF_AND_SHARP_BOUNDARY.md)、[谱次数核查](focused_shear/manuscript/AUTHOR_PRIMARY_PRIORITY_AUDIT_FINITE_SPECTRAL_DEGREE_AND_SHEAR.md) 及 [速率核查](focused_shear/manuscript/AUTHOR_PRIMARY_MINIMAX_SUBPOWER_RATE_SCOPE_AUDIT.md)。有限核查尚未确认等价核心定理，不能据此宣称优先权。特定一参数 ηζ 科学自标定有经审计结论；不代表任意未知光学响应。

## 最新精确范围与可复现算术

固定已知正二次透过率：完整源阈值仍23/24；入射剪切通常23/24，存在任意接近常数的例外（显式正交矩与守卫成立时24/25）。窗口前透过率加权的剪切在所述非退化守卫下24/25；守卫失效处不作一般结论。特定未知仿射加四次效率线、匹配点与科学流模型中，精确点标定可使完整源辨识至D23，整个模型在D24包含入射剪切歧义；另有充分次幂函数界和D22同模型点预算下界，二者不匹配。

[精确算术检查器](focused_shear/author_arithmetic_check/README.md) 已实际执行：3行通过、3个负控拒绝。只使用Python Fraction检验有理式、编码概率和类别记账；不是光学仿真、完整定理或最低资源证明。[手工符号证明核查](focused_shear/author_arithmetic_check/SYMBOLIC_PROOF_TESTS.md) 仍待人工独立重建。

## 一般已知正多项式谱权重（已审计）

在固定已校准的正多项式谱权重、单仿射源标签与明瞳 Airy 模型类，归一化条件源的**精确**阈值普遍为23/首次同律反例24。真实剪切取决于目标权重：D24 的窗口前光学加权目标有精确因式公共分支判据，固定入射目标有不同正交矩与高阶有限喷流判据；存在任意接近常数的例外。见 [证明与适用范围](focused_shear/manuscript/SCIENCE_GENERAL_POSITIVE_POLYNOMIAL_WEIGHT_EXACT_SOURCE_AND_TARGET_CRITERIA.md)。这些精确定理不直接推广到任意谱形或未知效率。进一步独立复核的充分有限光子界：紧致已知正多项式谱权重族需实际入射效率与系数裕量固定正，D≤23 两种剪切目标；D24 对光学加权目标需非退化守卫，入射目标还需特定正交矩为零。其剪切 RMSE 充分界为 C exp[−c log n/(loglog n)^2]，不是匹配下界、未知效率或守卫失效处的保证。

指定四参数互易效率族中，一个真实源端仿射标签即可通过高阶有符号喷流对效率与入射目标同时精确辨识，零标签有真实同律源—效率反例；低频行数不足仍不代表全律不足。固定有限参数标签联合科学估计与可选独立点参考的统计误差项分别处理。特定秩五锚定混合标定纤维在实际签名块通过高阶数据枢轴时可恢复目标，不要求聚合图像对称；仍有其他场景的同律别解。

## 实根二次谱权重的守卫零点（已审计）

固定已知正的重实根二次谱权重，在四阶守卫恰好为零时仍有严格五阶枢轴：窗口前光学加权剪切 D24 可辨识，首次反例 D25。不同实根时，守卫零点仅构成两条解析曲线，五阶枢轴至多在有限个孤立根对上未决（按谱权重整体归一化）；不能宣称这些根对存在或具有反例。这两类权重的固定入射剪切仍在 D24 失效。见[重根证明](focused_shear/manuscript/SCIENCE_REPEATED_REAL_QUADRATIC_ORDER5_EFFECTIVE_D24_GUARD_ZERO.md)与[异根证明](focused_shear/manuscript/SCIENCE_DISTINCT_REAL_QUADRATIC_GUARD_ARCS_ORDER5_EFFECTIVE_D24.md)。

指定嵌套实际谱标签菜单的六参数互易效率族最少两个标签，七参数族最少三个；仅限该菜单，非所有光学设计的下界。已知真实衰减 ε、符合覆盖要求的均匀 IID 真实入射设计，固定宽先验上的剪切匹配函数型速率由 nε 控制，非实际标签 HIT 数或效率参数的匹配下界。见[精确菜单定理](focused_shear/manuscript/SCIENCE_NESTED_POWER_TAGS_DEGREE5_6_EXACT_FIXED_MENU_MINIMA.md)及[有限入射率](focused_shear/manuscript/SCIENCE_NESTED_POWER_TAGS_ATTENUATION_TARGET_FINITE_MODULUS.md)。

新的二次谱权重补充：共轭复根的四阶守卫零点解析曲线上，五阶枢轴真实存在零点，有限数目；仍未证明该处存在同律剪切反例。不同实根可能例外至多35个归一化根对，另有六阶与至676阶的有限公共因式判定；未计算候选。另在指定秩五精确锚定纤维中，可用实际入射记录的观测矩阵作带拒答置信证书；严格裕量的紧致子先验才有有界回退无条件 RMSE。固定剪切差却近似同律会压低枢轴，但枢轴小不是反例。自适应标签下界只收费于已知可预测的真实施加强度期望，不是被标记的实际 HIT 数；非预先独立的光谱窥视标志不被包含。

## 主论文新增：同一观测、不同形状目标（已独立复核）

给出一个明确正源反例：均匀 κ∈[1,2]、η=κ/(1+κ)、位移 e₁/(1+κ)。两源在所有位姿下 Airy HIT/MISS 同律，入射协方差均为 I/4，窗口前光学透过率加权真协方差具有相反非零交叉项；有效目标各自有合法各向同性本征反拉回，但不同时声称入射本征各向同性。见[严格反例](focused_shear/manuscript/SCIENCE_EXPLICIT_INCIDENT_EFFECTIVE_POSITIVE_SAME_LAW_COUNTERPAIR.md)及[角度尺度与本征范围](focused_shear/manuscript/AUTHOR_EXAMPLE_CALIBRATED_UNITS_INTRINSIC_SCOPE.md)。已知完整外部源轮廓、有限个真正分离的可变光谱区间时，a 与 ad 仅需在各区间分别满足仿射于 1/κ，原始矩先合并后统一中心化；不含仅已知外部矩或有限噪声。独立匹配宽谱点在未知波长—截止映射下不足以确定真实入射形状，已有不同物理算子的同律反例；不反驳已校准算子定理。另有共同已校准算子下离开仿射守卫的确定性误差与线性同律歧义，非未知算子误差。

## 主论文再推进：外部信息等级、确定性歧义与有限剂量

只知外部每波长任意固定有限阶空间矩（含质心、二阶矩），在光谱间桥接正性储备条件下，仍需要活跃谱区间共享一组仿射系数；完整外部轮廓才允许按真正分离的区间独立系数。有限有界光学探针也可全部匹配而保留真实剪切歧义，但这只覆盖列明统计量，除非其确实穷尽有限实际类别，否则不等同连续旁路记录完整同律。固定已校准共同算子、满足储备的连通/分区类，各自的确定性最坏同律宽度与加权 L1 守卫距离（或分区距离之和）同阶，不是普遍有限光子下界。

即使已知完整外部轮廓，每个固定正间隙可辨识，间隙 g→0 的指定同一连续效率模型仍存在真实剪切差固定而原始 HIT 概率差至多 exp[−c log(1/g)/g] 的正源对，KL 随实际付费入射数乘其平方；对每个固定有限 C^k 源类，经重新构造也保持该必要计数下界，不包含统一所有导数或实解析先验。另一条独立付费外部谱标签测量有固定间隙下的置信上界，科学与外部流均按真实入射计费；不匹配上述下界或给出实用剂量。具体证据见最新 README 的相应 SCIENCE 与审计，以及 [人工复核清单](focused_shear/manuscript/AUTHOR_HUMAN_SYMBOLIC_VERIFICATION_GUARD_COUNTERPAIR.md)。

新增审计：共同光谱守卫的精确 L1 歧义宽度在固定有限矩阶下有显式桥接储备代价；固定有限探针组的常数依赖秩裕量，不能对任意探针统一。对于有限的完整校准控制菜单，可以匹配每个实际类别和共同自适应分配/停止的完整记录，连续记录位姿不同（精确联合律可识别恰当校准的外部场，不是单次样本）。真付费有限网格具有填充距离与独立单点计数误差上界；每点入射含 MISS。另有完全精确的 n×n 网格在固定正间隙下的确定性宽度上界和薄采样几何；不是最优率或有限光子证明。连通拟解析谱矩可由开外部区间唯一延拓，固定 Gevrey σ>1 则不能仅凭这一原理；不能把缺乏解析延拓当成光学反例。
主论文作者草稿开始整合，见[最小独立论文结构](focused_shear/manuscript/AUTHOR_MINIMAL_STANDALONE_CONTINUUM_PAPER_OUTLINE.md)和[模型、首个定理草稿](focused_shear/manuscript/AUTHOR_CALIBRATED_AIRY_MODEL_AND_THEOREM1.md)，未称为投稿稿。

## 英文主论文草稿与新增边界

已完成 [修订英文标题、摘要和引言](focused_shear/manuscript/AUTHOR_MINIMAL_CONTINUUM_TARGET_OPENING_REVISED.md)，并分别完成首个定理、[外部信息等级](focused_shear/manuscript/AUTHOR_THEOREM2_EXTERIOR_INFORMATION_HIERARCHY.md)与[间隙下界和独立付费固定间隙置信](focused_shear/manuscript/AUTHOR_THEOREM3_CLOSING_GAP_FIXED_GAP_PAID_CONFIDENCE.md)草稿。理论审计仍需转写到统一文稿，见[审读修订项](focused_shear/manuscript/AUDIT_AUTHOR_THEOREM1_THEOREM2_PROSE.md)，未声明投稿准备完成。

新的精确几何与正则性结论：整体科学场精确相同且外部精确 n×n 网格均值匹配，固定受保护间隙及外部矩下，目标差可指数收缩；这不涵盖含噪网格。有限二面体镜像姿态可保留外部场歧义，高阶谐波反例不一定是剪切歧义。未知随位姿变化的辅助标签增益/泄漏可产生精确同律不同目标，不是已知常数选择器失败；独立点参考可校准指定常数选择器，但不能代替外部源轮廓。固定统一所有阶 TV 谱导数包络下的平坦接触定理给出定性不可保持固定目标差的结论，不与每个固定有限 C^k 的下界相矛盾。1<σ<2 的 Gevrey 条件 Fourier 误差上界要求统一 sinc 保护或已去孔径，非光子剂量。另有已知混合色标签的精确 DC 摘要目标跨度判据；仅有限位姿不提供这些精确摘要，完整标签场的必要性及设备最优性不从该结果推出。

## 完整英文候选文稿（作者稿，不是投稿版本）

从 [Target Covariance and Shear Identifiability in Broadband Airy Imaging](focused_shear/manuscript/CONTINUUM_TARGET_CANDIDATE_MANUSCRIPT_REVISED.md) 开始阅读。摘要、引言、模型、三个主定理、固定间隙付费置信与确切反例已放在同一整合文稿；[独立范围审读](focused_shear/manuscript/AUDIT_INTEGRATED_REVISED_CONTINUUM_MANUSCRIPT.md)已通过。仍缺记录在案的人类独立逐证复核、完整证明文本和独立真实系统标定，未声称投稿就绪。更强条件 Fourier 的 Gevrey 定量上界（所有固定 σ>1，要求实际两侧测得保护窗口、已知 flat contact 等）单列[可选更新](focused_shear/manuscript/AUTHOR_OPTIONAL_APPENDIX_C_FIXED_GEVREY_MEASURED_SLIT_UPDATE.md)，未改变已审读的正文。
另有经审计的精确 DC 专项标签最小数多项式综合判据和近退化增益/误差证书，以及未知位姿选择器的匹配参考秩条件；这是特定摘要或特定标定族的结论，不是一般全光场最小硬件。

## 新的独立数学方向：固定已知解析谱标签的全律分类

任意固定有限个独立实解析颜色标签（实际互斥概率加剩余 HIT 和真 MISS）、解析目标权重、正连续 qη 与限定物理正性储备下，完整光学律的可辨识目标由有限消元所得唯一终端权重空间精确刻画；空间外有真实正源同律反例。这不是任意可重新设计标签最小数、有限噪声或硬件最优性。固定分数线性一标签 Π3/α 大于其普通 DC Π2/α，固定多项式/共分母二标签有 Π5/Q 与其 DC Π3/Q 的精确差异。平坦 C∞ 标签的单个无限阶 W 零点可产生额外精确谱分离，不能把解析结果不加条件推广。
固定 TV-Gevrey σ>1 的物理缩间隙构造给原始有界位姿记录无统一 Hölder 上界；特定可分离形状在充分直接 Fourier 历史下反而近线性有界。另有非可分离实际完整 Fourier 反例排除 θ>2/(σ+1) 的统一 Hölder 指数，仅跨已知缩间隙，未排除较小指数。
[一手文献近邻核查](focused_shear/manuscript/AUTHOR_PRIMARY_PRIORITY_SIGNED_AIRY_CUSP_COVARIANCE.md)和[光谱传递核查](focused_shear/manuscript/AUTHOR_PRIMARY_PRIORITY_SPECTRAL_TRANSFER_TAGS_EXTERIOR.md)明确承认经典 Airy 尖点、发散二阶矩及既有光谱反演工作；本次有限查阅未找到等价核心判据，但非原创性证明。

补充：任意固定合法谱标签菜单若其谱权重张成 Π_m/Q（正多项式 Q 次数不超过 m），已严格审计完整光学律可辨识目标权重是 Π_{2m+1}/Q，普通 DC 摘要仅 Π_{m+1}/Q。两条可自由重新设计的解析标签可以保留任何由两条固定解析标签完整场可恢复的指定形状目标，但可能无法复现整个六维可恢复权重空间。另在已知固定径向深度的 spin-2 模型，完整合格角向 Fourier 输入和左谱历史给出近线性条件上界；不涵盖任意形态或真实有限采样。另一篇候选论文的[英文开头](focused_shear/manuscript/AUTHOR_COMPANION_FIXED_ANALYTIC_MASKS_OPENING.md)与[首个定理](focused_shear/manuscript/AUTHOR_COMPANION_THEOREM1_FINITE_ANALYTIC_MASKS_RATIONAL.md)已形成，独立于主文稿。

## 伴随论文新定理：连接谱带与分离谱带的标签数量区别

连接且全局解析的指定目标，在合法解析标签可重新设计的模型下，完整类别场与通常 DC 摘要的最小标签数均在 0…3 且相等；这不意味着固定标签空间全等。完整已知外部轮廓且目标仅分段解析时，一条完整场可足够，而任意有限条全局解析标签的全局 DC 摘要仍可能不足；即便每个谱块分别提供普通 DC，也有真实两条完整场 vs 三条 DC 的例子。另有经过独立审计的 M 族，完整场最少 3M、分块 DC 至少 3M+⌈M/6⌉、至多 4M；尚未声称该例的 DC 精确最小值。固定有理谱标签数值无关的有限符号证书使用至多 2D+3 阶有符号喷流，已知统一枢轴下有保守确定性误差界和实际付费联合类别置信界；它们都不是硬件/实际数据最小性。

Gevrey 直接 Fourier 条件上界新进展：实际紧支撑的 spin2 径向阶数增长，利用阶乘尾项在 Abel 积分内单独处理，对任意固定 σ>1 可得每个严格 θ<1/σ 的条件 Hölder 上界。与既有 θ>2/(σ+1) 排除结果间仍有空缺；局部导数证书的抽象饱和不等于物理观测最小风险。

## 第二篇完整英文候选文稿（解析谱标签伴随论文）

[When Do Fixed Spectral Masks Identify Covariance in Airy Imaging?](focused_shear/manuscript/COMPANION_ANALYTIC_MASKS_CANDIDATE_MANUSCRIPT_REVISED.md) 已完成统一英文作者稿与[独立范围审读](focused_shear/manuscript/AUDIT_COMPANION_REVISED_INTEGRATED_SCOPE_READBACK.md)。其固定标签全律权重空间、DC 专项最小数、连接/分带目标与平坦光滑标签例外均有独立审计底稿；仍不代表人类完整证明签核或投稿就绪。与主论文分别维护。[可选后续分带数量附录](focused_shear/manuscript/AUTHOR_COMPANION_OPTIONAL_SEPARATED_EXTENSION_WIDE_LAURENT.md)记录加宽**多项式次数间隔**布局的精确全场 3M 与分块 DC 3M+⌈M/2⌉，原布局仅上下界，不是普遍硬件比率。
另有经独立审计的固定正间隙、合格完整角向及左光谱历史直接 Fourier 数据的非 Lipschitz 条件误差界：令 D=log(1/δ)，其所述源类上下界同为 δexp[Θ(D/logD)] 的对数损失阶，非同一常数或实际有限光子剂量。已知标签趋近特殊分数线性校准族时，同一物理正源对具有固定真实剪切差但原始概率差 O(ε)；真实因果入射计数下界与已知二元对照测试的 ε^-2 缩放不代表整个先验或设备最优。

## 可复现精确算术新增（实际执行）

[有理 Airy Hankel 小规模检查](focused_shear/author_arithmetic_check/RATIONAL_HANKEL_RUN_RECEIPT.md)已用 Python Fraction 实际运行：m=1,2,3 三组矩阵行列式、已知光学二阶修正与 DC/全律秩对照全部通过，两个故意翻转符号/漏扣修正的负控均拒绝。验收常数运行前独立审计；这只核对代数，不是完整定理、光学仿真或真实反例数值验证。

新增理论结果：固定解析标签全律的全权重空间可用至多 ceil(3m/2) 个重新设计的解析标签在分区普通 DC 摘要覆盖（完整外部轮廓已知，普通通道免费）；两条全场标签的例子达到 3/2，宽布局家族大 m 比率 7/6，普遍大 m 锐界未知。两侧受保护 Fourier 校准窗口的条件缩间隙阈值与未知有理标签分母下的正谱参考 Hankel/Vandermonde 函数标定均已审计；后者不提供外部延展源轮廓或剪切目标自动可辨识。两篇英文作者稿未被默默改写。

## 阅读入口与再次精确复现

[八项阅读入口](focused_shear/manuscript/AUTHOR_READER_MAP_CORE_AND_ANALYTIC_MASK_COMPANION.md)集中指出两篇作者稿、关键证明与实际算术收据；避免在数百文件中查找。主论文显式反例的[符号算术测试](focused_shear/author_arithmetic_check/CORE_COUNTERPAIR_RUN_RECEIPT.md)已实际执行：截止算子、谱矩作用、真实协方差符号/特征值上界、支持半径四组通过；四项故意错误（漂移符号、单位质量、补偿位移、特征值正性）全部拒绝。只使用精确分数/形式多项式，不数值积分 bump 或进行光学仿真；整观测同律、严格物理正性仍由解析证明支持。

另有无分母下界时的有理掩模加权 L1 校准幂次界 1/(2D)（特定参考与科学谱），近似标定只给原始及名义目标误差，不能保留实际精确跨度；合格同一射线复低频窗通过 Hermitian 和实际截止解析关系给双侧 Fourier 窗受控外推，不是其他角度或真实有限记录精确恢复。

## 中文快速阅读及主论文证明补全

可直接看[两篇作者稿中文概要](focused_shear/manuscript/AUTHOR_TWO_MANUSCRIPTS_EXECUTIVE_SUMMARY_ZH.md)和[研究优先级](focused_shear/manuscript/AUTHOR_CURRENT_RESEARCH_PRIORITIES_ZH.md)。最新已完成 [核心正源反例完整证明附录](focused_shear/manuscript/CORE_POSITIVE_COUNTERPAIR_FULL_APPENDIX_PROOF_CANDIDATE.md)及[首个定理充分性独立证明稿](focused_shear/manuscript/CORE_THEOREM1_SUFFICIENCY_FULL_PROOF_CANDIDATE.md)，均通过独立静态审计，区别于之前的证明提纲和实际符号算术；未记录人类独立逐证签核。其余连续权重必要性、外部信息等级和有限平滑度真实入射下界也在补全。原始英文整合候选稿保留不变。
另有标签概率约束的标定误差权衡、固定 rational 链数的分块 DC 上界、中央低复杂 Fourier 数据的特定形状目标和 gap 内条件界；请勿将这些局部确定性结论视作一般光学性能、实用剂量或硬件最小数。

## 主论文与伴随论文的独立证明补全

主论文新增完整的[连续目标必要性](focused_shear/manuscript/CORE_THEOREM1_NECESSITY_FULL_PROOF_CANDIDATE.md)、[外部信息等级](focused_shear/manuscript/CORE_EXTERIOR_INFORMATION_HIERARCHY_FULL_PROOF_CANDIDATE.md)、[有限控制菜单同律](focused_shear/manuscript/CORE_FINITE_PROBE_COUNTED_TRANSCRIPT_FULL_PROOF_CANDIDATE.md)、[标定准入及反例](focused_shear/manuscript/CORE_CALIBRATION_ADMISSION_FULL_PROOF_CANDIDATE.md)、[固定有限平滑度实际计数下界](focused_shear/manuscript/CORE_FIXED_CK_CAUSAL_COUNT_LOWER_FULL_PROOF_CANDIDATE.md)、[固定正间隙双流付费置信证明](focused_shear/manuscript/CORE_FIXED_GAP_PAID_CONFIDENCE_FULL_PROOF_CANDIDATE.md)。伴随论文新增[固定解析掩模全律完整证明](focused_shear/manuscript/COMPANION_FIXED_ANALYTIC_MASKS_FULL_PROOF_CANDIDATE.md)。各自附独立静态审计，未做人类逐证签核；不应把不同观测律的定理合并成同一个速率或装置性能。

伴随论文的[连通解析选定目标 0–3 掩模数完整证明](focused_shear/manuscript/COMPANION_CONNECTED_MINIMUM_FULL_PROOF_CANDIDATE.md)已按独立审计修正例中第二个相位权重及明确正通量/支撑条件，通过复审。它只给可以按指定目标重新设计的理想标签数，不断言固定掩模全权重等于 DC 权重或真实硬件最小数。[共同物理假设与局限](focused_shear/manuscript/AUTHOR_MAIN_COMPANION_PHYSICAL_ADMISSION_LIMITATIONS.md)供论文整合；真实 Euclid 投影验证仍未准入。

## 两篇整合作者稿（12 月 23 日 22:39）

- 主论文：[Which Target Covariances Does Broadband Airy Imaging Identify?](focused_shear/manuscript/CONTINUUM_TARGET_INTEGRATED_COMPLETE_CORE_AUTHOR_REVISION.md)（[独立审阅](focused_shear/manuscript/CONTINUUM_TARGET_INTEGRATED_COMPLETE_CORE_AUTHOR_REVISION_INDEPENDENT_READBACK.md)、[证明及复现检查清单](focused_shear/manuscript/AUTHOR_CORE_REVISION_REVIEWER_CHECKLIST.md)）。
- 伴随论文：[Exact spectral-mask observability for a selected Airy shear tensor](focused_shear/manuscript/COMPANION_ANALYTIC_MASKS_INTEGRATED_AUTHOR_PROOF_PACKAGE.md)（[独立全文证明对读](focused_shear/manuscript/COMPANION_ANALYTIC_MASKS_INTEGRATED_AUTHOR_PROOF_PACKAGE_INDEPENDENT_AUDIT.md)）。
- [理论示意图及原始 SVG](focused_shear/manuscript/figures/ideal_airy_observation_schematic.svg)，已实际渲染并目视检查排版；仅为观测定义示意，不是光学仿真。
- [六种观测律和入射计数对照](focused_shear/manuscript/AUTHOR_TWO_MANUSCRIPTS_OBSERVATION_LAW_METHODS_TABLE.md)、[高价值主张和先前工作边界](focused_shear/manuscript/AUTHOR_CORE_COMPANION_NOVELTY_STRESS_REVIEW.md)。补充：[付费连续外部源标签精确律](focused_shear/manuscript/CORE_PAID_CONTINUOUS_EXTERIOR_EXACT_LAW_LEMMA.md)、[付费外部流也计入的缩间隙下界](focused_shear/manuscript/CORE_THREE_OBSERVATION_LAWS_COMPARISON_AND_PAID_COUNT_EXTENSION.md)、[全阶平滑定性边界](focused_shear/manuscript/CORE_ALL_ORDER_FLAT_CONTACT_FULL_PROOF_CANDIDATE.md)。
旧作者稿、已恢复的原始文件与先前历史资料保留。新稿仍是理论作者工作稿，尚未经过人类逐证签核、实际装置独立校准或投稿决定。

## 环形孔径的实际理论拓展（12 月 24 日 01:04）

- [环形孔径两组算子精确对照](focused_shear/manuscript/AUTHOR_ANNULAR_BROAD_QUARTER_HALF_EXACT_CONTRAST.md)：同一 reciprocal cutoff 谱段 [1,3]、同一归一化目标 s³/10。中心遮挡半径比 1/4 时从完整未分色成像律精确辨识；1/2 时有在同一固定已知半遮挡算子下光学律完全一致但目标不同的正源对。两边数学与物理准入分别通过独立静态复审，不是一般比例阈值或实际装置性能。
- [四分之一遮挡恢复完整证明](focused_shear/manuscript/SCIENCE_ANNULAR_HIDDEN_CLEAR_SUM_DISJOINT_CUBIC_RECOVERY.md)与[半遮挡正源全律反例完整证明](focused_shear/manuscript/SCIENCE_ANNULAR_HALF_OBSTRUCTION_CUBIC_TWO_INTERVAL_POSITIVE_ALIAS.md)，各有相邻独立复审；[真实入射计数的直接后果](focused_shear/manuscript/AUTHOR_ANNULAR_QUARTER_HALF_COUNT_LAW_COMPARISON.md)。一般严格交叠及相切情形仍在研究。
- [伴随论文 0–3 标签数精确算术实跑收据](focused_shear/author_arithmetic_check/CONNECTED_0_TO_3_FIXTURE_ACTUAL_RUN_RECEIPT.md)：先冻结规范和独立审核，后实跑 3 种场景，正常退出 0 和故意错误退出 41、42 均精确匹配。仅核查有理系数和秩，不代替一般光学证明。

## 环形孔径立方目标精确阈值（12 月 24 日 01:09）

[统一精确阈值定理与三条完整证明入口](focused_shear/manuscript/SCIENCE_ANNULAR_CUBIC_COVARIANCE_EXACT_SUPPORT_THRESHOLD.md)。保守共同模型：固定已知均匀环形孔径、均匀正谱 [L,U]、已声明入射面单位光效、零色位移、整个闭谱带含端点真实源轮廓允许同一盘内的正性扰动。选定立方权重 s³ 的归一化预窗协方差**当且仅当** ρU<L 可由完整未分色正方窗 HIT/MISS 律确定。三支证明与独立数学/物理审计分别保留：[严格分离恢复](focused_shear/manuscript/SCIENCE_ANNULAR_HIDDEN_CLEAR_SUM_DISJOINT_CUBIC_RECOVERY.md)、[严格交叠正源反例](focused_shear/manuscript/SCIENCE_ANNULAR_STRICT_OVERLAP_GENERAL_CUBIC_ALIAS.md)、[相切端点通量正源反例](focused_shear/manuscript/SCIENCE_ANNULAR_TOUCHING_ENDPOINT_FLUX_CUBIC_ALIAS.md)。等号构造不使用谱原子。相切端点强制熄灭的其它先验、任意增益/色移、完整目标空间、实际装置和有限剂量均不在此统一定理内。[对数权重充分分支](focused_shear/manuscript/SCIENCE_ANNULAR_CROSS_ONLY_LOG_ROW_SUFFICIENCY.md)独立于立方阈值，无对数逆向判据。[有界一手查新](focused_shear/manuscript/AUTHOR_ANNULAR_BOUNDED_PRIMARY_PRIOR_ART_REVIEW.md)仅说明已核查段落未发现等同结果，不构成优先权结论。

## 临界点的稳定性与先验边界（12 月 24 日 01:14）

- [阈值统一作者稿最终对读](focused_shear/manuscript/SCIENCE_ANNULAR_CUBIC_COVARIANCE_EXACT_SUPPORT_THRESHOLD_INDEPENDENT_READBACK.md)；[三种精确谱域几何图](focused_shear/manuscript/figures/annular_cubic_threshold_support_geometry.svg)为定义示意，已实际渲染和目视核对。
- [临界下方真实入射次数下界](focused_shear/manuscript/SCIENCE_ANNULAR_NEAR_CONTACT_ACTUAL_INCIDENT_LOWER.md)：固定接触反例重用在同一个已知次临界算子，e=1/3−ρ；每个真实入射 KL≤B e²，固定或因果有界位姿 N_s 次的下界说明 N_s e²→∞ 为一致恢复必要条件，不是充分或最优剂量。
- [相切时全阶端点平坦的受限先验恢复](focused_shear/manuscript/SCIENCE_ANNULAR_TOUCHING_FLAT_ENDPOINT_RESTRICTED_CUBIC_RECOVERY.md)：要求实际源差在两个谱端点所有阶的 TV 导数均为零，不能用端点值或有限阶代替；不同先验，不反驳宽泛先验的等号反例。
- [阈值+统计必要条件的论文作者概要](focused_shear/manuscript/AUTHOR_ANNULAR_THRESHOLD_AND_NEAR_CONTACT_COUNT_FRAMING.md)、[对数 Green 端点构造的局部方法限制](focused_shear/manuscript/SCIENCE_ANNULAR_LOG_ENDPOINT_FLUX_METHOD_OBSTRUCTION.md)；没有一般对数权重判据。

### 统计充分界及有限阶端点条件（12 月 24 日 01:19）

- [实际原始 HIT/MISS 采样的保守充分界](focused_shear/manuscript/SCIENCE_ANNULAR_NEAR_CONTACT_HIDDEN_COLLAR_ACTUAL_COUNT_UPPER.md)：固定有界设计、已知 d=1/3−ρ>0，RMSE≤C exp(−c d⁷ loglog n)+D_g/n；d⁷ loglog n→∞ 充分。与先前必要界 n d²→∞ 相差甚远，绝非实用剂量或匹配速率。
- [固定临界同律对的导数匹配障碍](focused_shear/manuscript/SCIENCE_ANNULAR_CONTACT_NULL_FIXED_PAIR_DERIVATIVE_OBSTRUCTION.md)：在保持临界点精确同律且目标间隔有正下界的固定对集合，平方 Hellinger 距离为 Θ(e²)；允许随遮挡参数移动源的情形未由该证明覆盖。
- [固定任意有限阶实际端点导数一致仍有精确反例](focused_shear/manuscript/SCIENCE_ANNULAR_TOUCHING_FIXED_FINITE_ENDPOINT_JET_CUBIC_ALIAS.md)：与全阶实际源差平坦的恢复定理构成不同先验的边界；对每个固定有限阶成立，不承诺统一间隔或任意端点表。以上均有独立静态数学审核记录。

## 同一真实入射观测的超多项式必要条件（12 月 24 日 01:23）

- [任意预先固定整数阶的移动源补偿完整证明](focused_shear/manuscript/SCIENCE_ANNULAR_MOVING_SOURCE_ARBITRARY_FIXED_ORDER_COMPENSATION.md)：同一宽泛紧支撑正源类，每个固定 m 正的目标间隔可随 m 不同但不随 e=1/3−ρ 缩小，实际因果观测 KL≤B_m N_s e^{2m}。于是均匀一致性要求**每个固定 m 均有 N_s e^{2m}→∞**，即 log(1/e)=o(log N_s)。不能用与 e 一起任意增长的 m 或假定统一目标间隔。数学和物理审核通过。
- [二阶移动源补偿独立证明](focused_shear/manuscript/SCIENCE_ANNULAR_CONTACT_MOVING_SOURCE_QUADRATIC_COMPENSATION.md)；[改进的实际 iid 充分上界](focused_shear/manuscript/SCIENCE_ANNULAR_NEAR_CONTACT_SLIT_CONFORMAL_SQRT_GAP_UPPER.md)：√e loglog n→∞ 充分，必要与充分仍有巨大差距，两种观测方案不同，不能称最优或实用剂量。
- [固定 pupil 缩窄已知谱带的另一条下界](focused_shear/manuscript/SCIENCE_ANNULAR_FIXED_OBSTRUCTION_SHRINKING_KNOWN_BAND_COUNT_LOWER.md)在固定有限阶 TV 正则先验下仍排除任意固定多项式预算；不可混淆固定谱带改变遮挡的路径。[已知共同消色差卷积保持立方阈值](focused_shear/manuscript/SCIENCE_ANNULAR_CUBIC_THRESHOLD_KNOWN_ACHROMATIC_BLUR_INVARIANCE.md)为单独精确模型论证。
- [新的论文作者概要与证据图](focused_shear/manuscript/AUTHOR_ANNULAR_ARBITRARY_FIXED_ORDER_COMPENSATION_FRAMING.md)；人类逐证审阅、全面查新与实际设备校准仍未完成。

## 联合数量界（12 月 24 日 01:29）

- [联合阶数与真实入射数下界](focused_shear/manuscript/SCIENCE_ANNULAR_MOVING_SOURCE_UNIFORM_ORDER_EXPLICIT_JOINT_COUNT_LOWER.md)：固定共同 Gevrey-2 空间 bump 和两组端点系数，严格控制幅度 a_m 随 m 衰减，得到 R≥c a_m exp[−C N_s a_m²(B₀e)^{2m}]。允许按 N_s,e 决定 m 正是因为幅度与实际正性、归一化、计数条件已统一证明；不能当作统一非零目标间隔。[该下界证书内的阶数优化](focused_shear/manuscript/SCIENCE_ANNULAR_JOINT_LOWER_CERTIFICATE_FACTORIAL_BALANCE.md)并非真实最小风险的最优速率。
- [目前最强保守充分界](focused_shear/manuscript/SCIENCE_ANNULAR_NEAR_CONTACT_COMPLEX_COLLAR_THREE_HALVES_GAP_UPPER.md)：实际固定 iid 原始 HIT/MISS 观测，真实已知 e>0，RMSE≤C exp[−c e^(3/2) log n/loglog n]+D_g/n，故 e^(3/2) log n/loglog n→∞ 充分。这里的解析延拓与真实采样误差相连，不是假设可直接测得复 Fourier 数据。两边仍未匹配，数学和物理复审不等于真实设备验证。

## 主稿整合首轮与真实精确算术核验（12 月 24 日 01:35）

- [环形孔径主稿初始整合证明包](focused_shear/manuscript/ANNULAR_CUBIC_THRESHOLD_INTEGRATED_AUTHOR_PROOF_PACKET_INITIAL.md)保留为首轮作者稿，分项独立审阅数学通过；正在补足公开可复现证明链与少量措辞，更正版本将另存而不覆盖。28 个相对证明/审计链接已校验。
- [新增 annular Fraction 精确算术实际运行收据](focused_shear/author_arithmetic_check/ANNULAR_THRESHOLD_FRACTION_FIXTURE_ACTUAL_RUN_RECEIPT.md)：先独立锁定规范/源代码/预期，再隔离实跑；正控和四项故意错误 41–44 输出全部按字节一致，仅核查几何、行列式、端点通量及补偿多项式系数，不执行光学、证明或仪器验证。
- [符号化计数路径图](focused_shear/manuscript/figures/annular_count_regimes_symbolic.svg)已渲染，区分当前理论排除、尚未解决与充分的渐近路径，非数值性能曲线。[受限谱多项式先验](focused_shear/manuscript/SCIENCE_ANNULAR_TOUCHING_SPECTRAL_POLYNOMIAL_DEGREE_BRACKET.md)：临界点 5 次及以下全源辨识，67 次已有正源反例；实际最小阶数只确定在 [6,67]，与主理论的宽泛先验不同。

## 主稿更正作者版与完整证明附件入口（12 月 24 日 01:41）

- [环形孔径更正整合作者稿](focused_shear/manuscript/ANNULAR_CUBIC_THRESHOLD_INTEGRATED_AUTHOR_PROOF_PACKET.md)（[最终统计部分独立读回](focused_shear/manuscript/ANNULAR_CUBIC_THRESHOLD_INTEGRATED_AUTHOR_PROOF_PACKET_INDEPENDENT_STATISTICAL_READBACK.md)）及[完整证明文件集阅读地图](focused_shear/manuscript/ANNULAR_CUBIC_THRESHOLD_COMPLETE_PROOF_SHEET_MAP.md)。正文 + 相对链接的证明附件共同构成数学作者阅读包，原始首轮稿保留。当前正文与地图的相对链接均已实查存在（30 与 41 个），数学审计与人类逐证核查仍严格区分。
- [最强真实 iid 统计上界的完整独立证明](focused_shear/manuscript/SCIENCE_ANNULAR_NEAR_CONTACT_STRONGEST_ACTUAL_IID_UPPER_FULL_PROOF.md)及[独立全文读回](focused_shear/manuscript/SCIENCE_ANNULAR_NEAR_CONTACT_STRONGEST_ACTUAL_IID_UPPER_FULL_PROOF_INDEPENDENT_REDTEAM_AUDIT.md)：完整保留真实方窗拟合、平顶外推、signed germs、双唇解析延拓、狭缝共形映射和真实入射计数浓缩；速率未变。[五个实际执行的精确算术检查复现说明](focused_shear/author_arithmetic_check/README_REPRODUCE_FIVE_EXACT_FIXTURES.md)，十个代码/收据相对链接验证存在，均为系数/几何符号算术，不等于光学仿真或真实光场验证。

## 部分透射中心的精确阈值扩展（12 月 24 日 01:45）

[固定两区域振幅 pupil 的独立阈值作者附录](focused_shear/manuscript/SCIENCE_TWO_ZONE_FIXED_B_CUBIC_COVARIANCE_EXACT_THRESHOLD_ADDENDUM.md)（[完整附录独立读回](focused_shear/manuscript/SCIENCE_TWO_ZONE_FIXED_B_CUBIC_COVARIANCE_EXACT_THRESHOLD_ADDENDUM_INDEPENDENT_READBACK.md)）：固定已知振幅对比度 0<b≤1，A=D₁−bDρ，中心圆区振幅 1−b。正确功率归一化 Z_b=1−(2b−b²)ρ² 与内圈系数 b²ρ²，正连续谱带、单位已声明入射光效、零色位移及闭谱带正性源先验下，选定立方协方差仍当且仅当 ρU<L 可精确辨识。[严格分离](focused_shear/manuscript/SCIENCE_TWO_ZONE_FIXED_B_SEPARATED_CUBIC_EXACT_RECOVERY.md)和[交叠/相切正源反例](focused_shear/manuscript/SCIENCE_TWO_ZONE_FIXED_B_STRICT_OVERLAP_TOUCHING_CUBIC_ALIAS.md)已有独立静态审计。本附录**不改变**硬环形孔径主稿和已审核统计速率；不主张 b→0 的一致性、一般连续光阑透射分布、实际上游总通量或硬件性能。

## 中文导读与复现冻结规范（12 月 24 日 01:50）

- [中文研究导读](focused_shear/manuscript/AUTHOR_ANNULAR_RESEARCH_SUMMARY_ZH.md)及[发表前核验清单](focused_shear/manuscript/AUTHOR_ANNULAR_PUBLICATION_READINESS_TRIAGE.md)：精确几何阈值、必要/充分统计界、联合阶数成本、两区域固定对比度推广，并明确尚待人类证明核查、完整查新与真实系统准入。
- [立方谱目标的物理解释](focused_shear/manuscript/AUTHOR_ANNULAR_CUBIC_TARGET_PHYSICAL_INTERPRETATION.md)：由真实圆孔传递奇数项的线性消去产生，并非任意选多项式；在已知理想 η∝s^−3 条件下对应真正的入射源协方差，非单位效率相切证明仍单独核验，未声称任何实际仪器满足该曲线。
- [已审核的固定 b 两区域实际 iid 充分界](focused_shear/manuscript/SCIENCE_TWO_ZONE_FIXED_B_ACTUAL_IID_UPPER_TRANSFER.md)与[移动源必要界](focused_shear/manuscript/SCIENCE_TWO_ZONE_FIXED_B_MOVING_SOURCE_COUNT_LOWER.md)，各自常数允许依赖固定 b；另有[消失对比度的必要计数条件 N b²→∞](focused_shear/manuscript/SCIENCE_TWO_ZONE_VANISHING_CONTRAST_B_COUNT_NECESSITY.md)在另一指定参数路径。三者都不主张等上游入射通量、联合 b,d 或最优实际剂量。
- [小型真实 Fourier 传递示例数学规范](focused_shear/author_arithmetic_check/ANNULAR_TOUCHING_TINY_FOURIER_ILLUSTRATION_MATH_PRELOCK.md)、[误差及资源上限预注册](focused_shear/author_arithmetic_check/ANNULAR_TOUCHING_TINY_FOURIER_ILLUSTRATION_ERROR_AND_CAP_PRELOCK.md)已获独立[数学预审](focused_shear/author_arithmetic_check/ANNULAR_TOUCHING_TINY_FOURIER_ILLUSTRATION_INDEPENDENT_MATH_PRELOCK_AUDIT.md)与[物理预审](focused_shear/author_arithmetic_check/ANNULAR_TOUCHING_TINY_FOURIER_ILLUSTRATION_INDEPENDENT_PHYSICAL_PRELOCK_AUDIT.md)。**当前仍 HOLD**：无合并源码 pin、无独立源码验收、未执行；不会提前写数值结果。真实单色归一化 OTF 的两个预选频率，仅 Fourier 传递，不是实际方窗 HIT/MISS 仿真或通过数值容差证明全光学律相等。

## 真实入射目标解释以及实际两频率光学传递例证（12 月 24 日 02:00）

- [已知正谱效率下普通入射协方差的精确阈值附录](focused_shear/manuscript/SCIENCE_ANNULAR_KNOWN_EFFICIENCY_INCIDENT_COVARIANCE_EXACT_THRESHOLD_ADDENDUM.md)：在实际已知归一化硬环形孔径、η=c(L/s)^3、qη 在闭带连续严格正、零色移和相应源先验下，选定立方相对权重恰为真正的未加权入射源协方差 τ=1，精确阈值仍为 ρU<L。独立审核确认非单位效率接触反例，未声称实际装置达到该曲线或直接输出统计速率。
- [真实归一化 OTF 两频率数值例证已执行并通过](focused_shear/author_arithmetic_check/ANNULAR_TOUCHING_TINY_FOURIER_ILLUSTRATION_ACTUAL_RUN_RECEIPT.md)：一次 4.68s 受限执行，使用先冻结的实际正源对、真实物理截止及共同 ε。r=1/16、7/8 两个系数范数化的带谱 Fourier 积分误差区间均含0（显示区间 ±10^−18），实际同振幅非零负对照 [0.762048594867829361,0.762048594867829362] >2/3。预注册守卫通过，[真实输出](focused_shear/author_arithmetic_check/ANNULAR_TOUCHING_TINY_FOURIER_ILLUSTRATION_ACTUAL_STDOUT.json)、[源代码](focused_shear/author_arithmetic_check/verify_annular_touching_fourier_transfer.py)、[独立实际记录值核对](focused_shear/author_arithmetic_check/ANNULAR_TOUCHING_TINY_FOURIER_ILLUSTRATION_ACTUAL_RUN_INDEPENDENT_VALUE_REVIEW.md)均保存。**这不是全光学律相等的数值证明、方窗 HIT/MISS 图像仿真或实测。** 该严格正性证明所选物理协方差差异保守到约 10^−2700，例证不能证明实际可观测量级；现有精确光学定理仍由独立解析证明支持。没有再次运行。

## 等真入射预算的最小理想补救标签（12 月 24 日 02:10）

- [一个匹配立方目标的已知同核光谱 HIT 标签](focused_shear/manuscript/SCIENCE_ANNULAR_CALIBRATED_MATCHING_CUBIC_HIT_TAG_UNIFORM_UPPER.md)，独立数学、物理审计通过。固定均匀 reciprocal cutoffs [1,3]、unit admitted gain、零色位移、真实每次入射只有标签 HIT、其余 HIT 或真正 pooled MISS 三个互斥结果。h=s³/54 的计算前窗均值5/27；不增加入射光子数。该已知标签不需要缩小隐藏谱领间隙即可直接提取立方加权矩，固定 iid 真计数风险上界 C exp(−c log n/loglog n)+D_g/n 在已知 ρ∈[1/4,1/2] 一致适用。严格分离时 0 个新增理想标签足够，接触及交叠时自由设计的已知同核概率标签最少 1 个；不是实际硬件通道/读取数。
- [同一已知算子与同一真实入射次数的严格比较](focused_shear/manuscript/SCIENCE_ANNULAR_MATCHING_CUBIC_TAG_EQUAL_ACTUAL_INCIDENCE_COMPARISON.md)：在已知 ρ_n=1/3−n^−a（固定 a>0）时，未标记实际有界因果观测在同样 n 次真入射下的最坏 RMSE 具有正下界（选固定 m>1/(2a)），但已校准的一个目标匹配标签的固定 iid 真计数上界趋零。无需免费点参考或额外光子；并非所有有限 n 的普遍节省或实际实现证据。
- [扩展支持域的相对剪切反例](focused_shear/manuscript/SCIENCE_ANNULAR_TOUCHING_EXPANDED_SUPPORT_RELATIVE_SHEAR_ALIAS.md)在可能极大的新固定紧支撑 R 下可严格超过 1/15000；不同于原冻结小源，不能视为实用可分辨性。[低阶边缘因子](focused_shear/manuscript/SCIENCE_ANNULAR_TOUCHING_REDUCED_EDGE_MULTIPLIER_ORDER_CEILINGS.md)把保守空间导数上限从 554 降到 298，[Bernstein 包络](focused_shear/manuscript/SCIENCE_ANNULAR_BERNSTEIN_POSITIVITY_ENVELOPE_ALTERNATE_WITNESS.md)改进另一候选正性幅度证书；没有替换已实跑例证、没有新数值幅度/实用检测结论。[已知实际效率谱形的目标容差](focused_shear/manuscript/SCIENCE_INVERSE_CUBIC_KNOWN_ACTUAL_GAIN_RELATIVE_SHAPE_TARGET_TOLERANCE.md)仅为确定性目标偏差，不是实测校准误差。

## 环形主线：补救标签与标定效率（独立静态复核）

已知正效率下，[匹配立方标签](focused_shear/manuscript/SCIENCE_ANNULAR_KNOWN_EFFICIENCY_MATCHING_CUBIC_HIT_TAG.md)仍给出严格分离 0、接触/重叠 1 的理想标签最小数及固定已知标定的 IID 充分界。逆立方效率使所选目标等于普通真实入射协方差。另有[触点谱多项式六阶注入](focused_shear/manuscript/SCIENCE_ANNULAR_TOUCHING_CROSS_MONODROMY_DEGREE_SIX_INJECTION.md)与[比例标签信息序](focused_shear/manuscript/SCIENCE_ANNULAR_PROPORTIONAL_CUBIC_TAG_BLACKWELL_ORDER.md)：较强标签可随机稀疏化为较弱标签，同一真入射预算，但不意味着硬件最优。新设计的[理想端口算子](focused_shear/manuscript/SCIENCE_IDEAL_SAME_KERNEL_COLOR_ONLY_HIT_ROUTING_PHYSICAL_BOUNDARY.md)不等于可制造设备。

[实际匹配标签自适应统计下界](focused_shear/manuscript/SCIENCE_ANNULAR_MATCHING_CUBIC_TAG_ACTUAL_ADAPTIVE_SUBPOWER_LOWER.md)已通过独立数学与物理范围审核：已知固定孔径、单位效率、宽连续源先验、实际三类别记录，最坏 RMSE 的对数阶与 IID 充分界相匹配，均为 log n/loglog n 尺度（常数不匹配）。即使标签消除不可辨识性，也不存在该宽先验上的统一多项式收敛率；非实测或具体剂量结论。

已复核新增：[最大比例标签统计界](focused_shear/manuscript/SCIENCE_ANNULAR_MAXIMAL_PROPORTIONAL_TAG_DIRECT_UPPER_LOWER.md)（不等于全局最优）、[普通观测联合下界与秩一障碍](focused_shear/manuscript/SCIENCE_ANNULAR_UNTAGGED_COMBINED_LOWER_AND_RANK_ONE_OBSTRUCTION.md)、[固定谱宽的对数速率常数](focused_shear/manuscript/SCIENCE_ANNULAR_MATCHING_TAG_BANDWIDTH_LOG_RATE_CONSTANTS.md)。常数仍未匹配；固定有限 C^K 与任意阶正则性不可混同。无新实验或硬件性能主张。

## 当前优先阅读：统一论文候选稿

[When broadband annular imaging identifies a source covariance: geometry, conditioning, and retained spectral information](focused_shear/manuscript/AUTHOR_ANNULAR_SINGLE_PAPER_NARRATIVE_REVISED.md) 已通过独立数学/物理范围终审：一个明确的几何临界条件、临界附近普通观测统计病态、同一真实入射预算的单标签补救及固定已知孔径时的匹配对数风险阶。完整证明、代码与读回核验见稿内链接。仍待人类证明审查、全面查新及实际标定，未投稿；初稿保留。

[全范围仿射标签](focused_shear/manuscript/SCIENCE_ANNULAR_FULL_RANGE_AFFINE_TAG_BLACKWELL_AND_CAUSAL_NONREVERSE.md)严格优于已有最大比例标签（指定同核、真入射模型；接触/重叠有因果不可反向模拟证明），[直接统计界](focused_shear/manuscript/SCIENCE_ANNULAR_FULL_RANGE_AFFINE_TAG_DIRECT_SCORE_AND_SUBPOWER_LOWER.md)仍为匹配对数阶。固定有限光谱光滑性不能消除该统计困难，当前[解析延拓方法极限](focused_shear/manuscript/SCIENCE_ANNULAR_NEAR_CONTACT_STAGED_ANALYTIC_TRANSPORT_METHOD_CEILING.md)不是物理最优性定理。另存[窄范围原始文献](focused_shear/manuscript/AUTHOR_ANNULAR_NARROW_PRIMARY_PRIORITY_READ.md)与[HST/WFC3 名义几何量级](focused_shear/manuscript/AUTHOR_ANNULAR_HST_WFC3_NOMINAL_GEOMETRY_PLAUSIBILITY.md)。后一项不把实际望远镜判为理想模型或宣称适用。

[固定复解析谱 TV 先验的下界](focused_shear/manuscript/SCIENCE_ANNULAR_MATCHING_TAG_FIXED_ANALYTIC_TV_SUBPOWER_LOWER.md)独立复核通过：一个固定复邻域和固定 TV 上界、严格基线储备下，实际标记观测仍没有统一代数收敛率。反例振幅随阶数变化，非所有解析先验或未标记精确歧义结论。

[不同标签支路的已知加权模糊协方差](focused_shear/manuscript/SCIENCE_ANNULAR_MATCHED_TAG_DISTINCT_BRANCH_KNOWN_WEIGHTED_BLUR_TENSOR.md)精确定理已复核：色依赖中心模糊可未知，有限矩与所选加权模糊张量已知足以校正；这是新观测律，不能直接继承同核等预算比较或有限计数速率。

[直接仿射标签族的精确分类](focused_shear/manuscript/SCIENCE_ANNULAR_DIRECT_AFFINE_CUBIC_TAG_UNIQUE_GREATEST_FAMILY.md)表明全范围标签在该族唯一最强（交换标记等价）；[非直接二次标签](focused_shear/manuscript/SCIENCE_ANNULAR_QUADRATIC_TAG_EXACT_CUBIC_TARGET_NON_DIRECT.md)却同样能通过完整光场精确恢复立方目标，所以不是所有标签的全局最优。[独立付费点参考](focused_shear/manuscript/SCIENCE_ANNULAR_DISTINCT_BLUR_TAG_PAID_REFERENCE_AND_NO_REFERENCE_ALIAS.md)校正不同支路的加权模糊矩，另有无参考反例。[拟议仿真及讨论](focused_shear/manuscript/AUTHOR_ANNULAR_DISCUSSION_PRIOR_NOMINAL_SCALE_AND_SIMULATION_HOLD.md)目前 HOLD，未执行或重跑，实际可检测正源仍需证明。

[真实耦合模型的有限喷流与轮廓障碍](focused_shear/manuscript/SCIENCE_ANNULAR_NEAR_CONTACT_ACTUAL_COUPLED_JET_MONODROMY_OBSTRUCTION.md)已复核：任意预定有限阶中心系数可以完全相同但目标不同；不是完整解析函数相同或所有估计器失败。[仿真证据可行性 HOLD](focused_shear/manuscript/AUTHOR_ANNULAR_SIMULATION_WITNESS_FEASIBILITY_HOLD.md)明确记录现有正源证书不足以达到预设可见对比与概率差两个门槛，未执行。

[直接位姿矩估计分数与对偶范数障碍](focused_shear/manuscript/SCIENCE_ANNULAR_DIRECT_POSE_MOMENT_SCORE_DUAL_NORM_OBSTRUCTION.md)已复核：有限实用位姿区域内存在逼近目标矩的线性分数，但在固定解析谱先验中控制偏差会迫使分数对比范数极快增长，真实类别噪声传递为光子代价。非最优权重或非线性估计器普遍不可能性。

[中文研究现状和论文取舍](focused_shear/manuscript/AUTHOR_ANNULAR_LATEST_SCIENTIFIC_STATUS_AND_TRIAGE_ZH.md)、[设计与统计补充稿](focused_shear/manuscript/AUTHOR_ANNULAR_V66_DIRECT_VS_NONDIRECT_DESIGN_AND_ACTUAL_STATISTICS_ADDENDUM.md)、[独立价值/查新边界](focused_shear/manuscript/AUTHOR_ANNULAR_MAIN_SCIENTIFIC_CLAIM_PRIORITY_TARGET_NATURALNESS_INDEPENDENT_REVIEW.md)。重要：单位已知效率、已知中心硬环形孔径的普通无权协方差本来在所有ρ下可辨识；新阈值针对立方加权目标。已知逆立方存活率使这一目标等于普通真实入射协方差，但不是实际默认透过率。另有[二次标签同阶统计界](focused_shear/manuscript/SCIENCE_ANNULAR_QUADRATIC_NONDIRECT_TAG_ACTUAL_IID_AND_ADAPTIVE_RATES.md)静态数学复审及[独立模糊支路仿射色位移校正](focused_shear/manuscript/SCIENCE_ANNULAR_DISTINCT_BLUR_TAG_AFFINE_CHROMATIC_MEAN_AND_NARROW_NONLINEAR_ALIAS.md)精确定理。无投稿、实际器件性能或优先权保证。

[固定支撑的耦合正性必要界](focused_shear/manuscript/SCIENCE_ANNULAR_FIXED_SUPPORT_COUPLED_POSITIVITY_TOP_COEFFICIENT_BOUND.md)考虑整个多项式微分和的抵消，不只是逐项上界；缺少最高次/目标系数比的明确界，不足以证明仿真门槛可达或不可能。

[有限有符号频谱系数的标签族分类](focused_shear/manuscript/SCIENCE_ANNULAR_CUBIC_SIGNED_JET_RATIONAL_MASK_FAMILY_CLASSIFICATION.md)已独立复审：前三阶所需行满足 s³∈span{1,s,h,sh}，正源反例说明不满足时有限喷流不足；并非完整光场必然不足。三类合理谱函数（立方+线性、二次、带外部简单极点有理函数）每个仿射等价类有自己的全范围最强标签。[引言精确目标限定](focused_shear/manuscript/AUTHOR_ANNULAR_INTRO_SELECTED_TARGET_CAVEAT_OPTIONAL_COPY_PATCH.md)保留选定三次目标与已可辨识普通无权目标之区别。

[显式直接 Legendre 矩分数上界](focused_shear/manuscript/SCIENCE_ANNULAR_MATCHING_TAG_EXPLICIT_DIRECT_LEGENDRE_MOMENT_SCORE_UPPER.md)数学和物理双复审：实际 IID 位姿/标签记录、已知线性权重的偏差与噪声上界，不需要非线性场拟合；没有计算实际权重或器件精度结论。[双支路已知色位移校正](focused_shear/manuscript/SCIENCE_ANNULAR_FROZEN_CUBIC_TWO_LANE_CENTROID_ROW_CORRECTION.md)仅给出有限矩摘要条件。[固定配方正性对比度限制](focused_shear/manuscript/SCIENCE_ANNULAR_LITERAL_REDUCED_HERMITE_TOP_RATIO_AND_SMOOTH_CANCELLATION.md)解释为何此前硬环形特定配方不能用于当前仿真门槛，未断言所有正源反例都不可见。[人类作者逐证检查清单](focused_shear/manuscript/AUTHOR_ANNULAR_INTEGRATED_NARRATIVE_HUMAN_PROOFREAD_CHECKLIST.md)仍需实际完成。

[一般有理有限频谱喷流标签族统计界](focused_shear/manuscript/SCIENCE_ANNULAR_RATIONAL_JET_TAG_FAMILY_ACTUAL_SUBPOWER_RATES.md)数学和物理双复审：固定已知合法谱函数、或明确参数守卫的已知序列，均有实际计数对数阶，不比较不同谱函数风险。[硬环形特定端点构造的次数障碍](focused_shear/manuscript/SCIENCE_ANNULAR_TOUCHING_GREEN_BRANCH_MOMENT_DEGREE_BARRIER.md)解释平滑内部辅助不能大幅降低该配方的导数负担，非所有反例的下界。[更新版统一论文](focused_shear/manuscript/AUTHOR_ANNULAR_THRESHOLD_DESIGN_ANALYTIC_STATISTICS_INTEGRATED_NARRATIVE.md)已独立静态复审，含目标限定、直接与非直接标签、解析谱先验真实统计边界；校正状态 v2 将另存。

[直接分数的真实标定误差界](focused_shear/manuscript/SCIENCE_ANNULAR_DIRECT_SCORE_KNOWN_ROW_AND_RAW_MODEL_ROBUSTNESS.md)已独立复审：已知实际谱权重误差引起普通协方差目标偏差；真实位姿概率模型误差则受估计权重范数放大。不是实际漂移测量、器件容差或不可避免误差下限。

**建议现在阅读[统一论文 v2](focused_shear/manuscript/AUTHOR_ANNULAR_THRESHOLD_DESIGN_ANALYTIC_STATISTICS_INTEGRATED_NARRATIVE_V2.md)**：完整初版范围复审及 v2 独立文字读回通过，更新二次标签物理复审及显式符号直接估计器；完整证明与审查链接保留。[两项符号权重算术检查规范](focused_shear/manuscript/AUTHOR_ANNULAR_DIRECT_LEGENDRE_TWO_WEIGHT_ARITHMETIC_PRELOCK_SPEC.md)只验证规范，尚未运行或产生实际权重。

## 分开的新模型：相位正交核心光瞳

[显式四次多项式正源反例](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_TOUCHING_EXPLICIT_DEGREE4_POSITIVE_PAIR.md)数学及物理双复审：一个归一化被动光瞳，外圆与同心核心的复振幅正交；固定宽源支持半径45，完整实际方形 HIT/MISS 同律，选定归一化协方差/剪切差严格大于 2.5×10⁻⁶（剪切需选定本征各向同性）。这是不同物理模型，不是原硬环形反例或实测/可检测结论；原仿真仍 HOLD。另存[实际光瞳归一化](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_ACTUAL_PUPIL_NORMALIZATION_PHYSICAL_SCOPE.md)和[经典文献边界](focused_shear/manuscript/AUTHOR_QUADRATURE_CORE_PRIMARY_LITERATURE_SCOPE.md)。[稀疏谱线空间障碍及有限模板 root-n](focused_shear/manuscript/SCIENCE_SPARSE_LINES_SPATIAL_OBSTRUCTION_AND_FINITE_TEMPLATE_ROOT_N.md)、[直接分数正则化预算](focused_shear/manuscript/SCIENCE_ANNULAR_DIRECT_SCORE_REGULARIZATION_KNOWN_RAW_ERROR_BUDGET.md)也已复审。

[固定相位核心光瞳完整几何阈值](focused_shear/manuscript/SCIENCE_FIXED_QUADRATURE_CORE_EXACT_CUBIC_THRESHOLD.md)数学及物理双复审：指定已知归一化双尺度光瞳，立方目标在 ρU<L 精确可辨识，接触/重叠有实际正源同律反例。重叠构造空间微分≤4 阶，接触≤10 阶；固定 R40 的量级另属一个例子，不统一到其它参数。无实际器件/统计速率转移。

[相位核心独立论文补充稿](focused_shear/manuscript/AUTHOR_FIXED_QUADRATURE_CORE_EXACT_CUBIC_THRESHOLD_ADDENDUM.md)已整理好完整证明链接和与硬环形模型的区别；主稿 v2 保持不变，固定宽源反例不转化为实际仪器性能。

[相位核心匹配标签实际计数对数阶](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_MATCHING_TAG_ACTUAL_SUBPOWER_RATES.md)、[逼近接触的移动源下界](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_NEAR_CONTACT_ACTUAL_MOVING_COUNT_LOWER.md)数学及物理双复审，通过精确二项式残差给出每固定阶真实因果 KL 的 ne^(2m+1) 界（目标差依阶数，不是最优速率）。[恢复混合项破坏固定反例](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_FIXED_PAIR_FAILURE_UNDER_RESTORED_MIXED_OVERLAP.md)只限该源对，不是任意相位可辨识。[固定 R40 二假设同预算比较](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_R40_PAIR_ONLY_EQUAL_N_COUNT_COMPARISON.md)无需声明广泛源估计风险，但实际标签概率差与曝光仍未数值认证。[单篇论文取舍](focused_shear/manuscript/AUTHOR_PAPER_FOCUS_HARD_ANNULUS_VS_QUADRATURE_CORE_DECISION.md)和[证明组织图](focused_shear/manuscript/AUTHOR_SINGLE_PAPER_PROOF_MAP_HARD_ANNULUS_QUADRATURE_ACTUAL_DESIGN.md)建议主稿保持科学论证集中。

[相位核心 R40 实际标签响应解析下界](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_R40_TAG_ACTUAL_BROAD_POSE_CONTRAST_LOWER.md)已验证：一个预定傅里叶点的实际方窗标记传递有严格下界，可推出一个极宽有限位姿盒中的非零实际概率响应。但保守数值极小，未定位具体姿势，不说明小区域可检测，原硬环形仿真门槛仍 HOLD。

[第二模型广泛源先验同预算分离](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_COMMON_PRIOR_EQUAL_N_SEPARATION.md)数学和物理双复审：固定已知临界逼近路径、同一紧源先验与同一真实入射 n，普通因果观测最坏误差有正下界，而单匹配标签 IID 估计风险趋于零。不同于 R40 固定两源对比。[透明真实光学窗口统计充分界](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_UNTAGGED_ACTUAL_IID_TRANSPARENT_COLLAR_UPPER.md)与硬环模型有同阶保守充分条件。另有[有限模板失配反例](focused_shear/manuscript/SCIENCE_FINITE_TEMPLATE_MISSPECIFICATION_ACTUAL_FINITE_MENU_ALIAS.md)，说明固定有限位姿菜单完美拟合不代表真实目标无误。[新光瞳绝对傅里叶标量仿真规范](focused_shear/manuscript/AUTHOR_QUADRATURE_CORE_R40_ABSOLUTE_FOURIER_ILLUSTRATION_PRELOCK_SPEC.md)仅数学规范审核通过，尚未执行。[单篇论文计划更新](focused_shear/manuscript/AUTHOR_PHASE_CORE_EQUAL_N_STATUS_SINGLE_PAPER_PLAN_UPDATE.md)。

[较小支撑严格重叠正源反例](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_STRICT_OVERLAP_COMPACT_POSITIVE_PAIR.md)双复审通过：固定相位核心已知光瞳 β=√2、ρ=.5、[1,3]，真实源支持半径105/32，本征回拉支持<7/2，普通完整观测同律而选定归一化协方差/剪切差>4×10⁻⁶。与R40触点例及原硬环模型均不同，无实际标签信号/器件结论。[单次真实入射的新增贝叶斯信息](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_DIRECT_TAG_ONE_INCIDENCE_INCREMENTAL_BAYES_MSE.md)在指定两源先验、直接仿射标签族中精确比较额外平方损失收益，并非多次曝光或RMSE倍率。

[较小支撑源对实际标记傅里叶下界](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_COMPACT_PAIR_ACTUAL_TAGGED_FOURIER_CONTRAST.md)独立复审：固定 r=1/32 的真实方窗期望场标记傅里叶绝对差>1/8192000000，非实际位姿计数概率。[普通观测显式双分量线性矩估计器](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_UNTAGGED_EXPLICIT_TWO_COMPONENT_DIRECT_SCORE_UPPER.md)数学复审通过，免场拟合但保守充分率未改善。[单一配对内部模板三次宽度标度](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_INTERIOR_VECTOR_TEMPLATE_CUBIC_WIDTH_SCALING.md)上下界同时成立，不能外推到全歧义纤维。[原始文献区别](focused_shear/manuscript/AUTHOR_PRIMARY_FORWARD_INVERSE_TARGET_DISTINCTIONS_READBACK.md)不作全面优先权证明。

[有限次数已知两源的贝叶斯标签严格优势](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_DIRECT_AFFINE_FINITE_N_BAYES_STRICTNESS.md)独立复审：真实固定重复位姿存在不同条件标签概率时，全范围标签在直接仿射族严格优于非置换较弱标签；接触点有限 n 自适应最优优势需紧实际菜单。不是普遍 RMSE比、统一风险差或现实曝光结论。

**[完整多项式目标权重空间](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_EXACT_POLYNOMIAL_TARGET_ROW_SPACES.md)** （相位核心固定已知模型）数学与物理双复审：严格分离时恰为 span{1,s,s³}，接触/重叠时恰为 span{1,s}。任何其他多项式方向有物理正源同律反例（适用原始二阶矩，非负归一化目标的中心协方差；一阶矩中心条件单列）。由此可见立方权重是唯一新增多项式方向，不是任意自造特例。[作者意义备忘录](focused_shear/manuscript/AUTHOR_QUADRATURE_CORE_POLYNOMIAL_TARGET_ROW_SPACE_SIGNIFICANCE.md)。[较小源对单一真实位姿响应](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_COMPACT_PAIR_MODERATE_POSE_TAGGED_PROBABILITY_BOUND.md)数学审核通过，固定对齐单位方窗 p=(1,0) 实际标记期望概率差有极小但明确非零的解析界。不是实测/实用剂量。

**[硬环形光瞳完整多项式权重空间](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_EXACT_POLYNOMIAL_TARGET_ROW_SPACES.md)**数学与物理双复审：同样在 ρU<L 为 span{1,s,s³}、接触/重叠为 span{1,s}，与相位核心模型一致，但各自使用不同真实光学分支和正源构造。[两模型共享结论的范围](focused_shear/manuscript/AUTHOR_SHARED_TWO_PUPIL_POLYNOMIAL_TARGET_ROW_SPACE_SCOPE.md)。特别注意：[硬环形的对数权重](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_TARGET_SINGLE_HIDDEN_CROSS_COLLAR_SUFFICIENCY.md)在严格全谱部分交叠窗口存在时可识别，甚至某些立方不可辨识情形；不等于所有非多项式权重已分类，窗口缺失情形仍待证明。

[硬环形宽谱对数权重同律正源反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_BROAD_LOG_MELLIN_POSITIVE_ALIAS.md)双复审：已有严格充分不可辨识条件 U/L>u/(ρl)；更强候选仍待审核，不将中间区间或等号判定为已解决。[两模型始终可辨识的常数和线性权重真实统计界](focused_shear/manuscript/SCIENCE_TWO_PUPILS_ALWAYS_ROWS_ACTUAL_UNTAGGED_SUBPOWER_RATES.md)双复审：固定已知单位增益、均匀谱、紧源宽先验，实际普通记录对两目标的对数阶上下界统一穿过接触点。非所有目标或实际剂量。参见[定理层级备忘录](focused_shear/manuscript/AUTHOR_SHARED_POLYNOMIAL_GUARDED_LOG_FINITE_JET_HIERARCHY.md)。

[固定单标签任意有限阶有符号中心喷流目标空间](focused_shear/manuscript/SCIENCE_TWO_PUPILS_SINGLE_MASK_ALL_FINITE_SIGNED_JET_TARGET_CLASSIFIER.md)双复审：常规 W+sW；非恒定 Möbius 标签有一个额外行由五阶给出，任意更高但固定有限阶不能再增加该空间。正源反例可匹配指定有限阶所有方向，不是完整光学场同律或同一源对全阶相同。

**[硬环形对数权重严格两侧分界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_TARGET_STRICT_CROSS_OVERLAP_MELLIN_ALIAS.md)**数学和物理双复审：定理在 U/L<(1+ρ)/(1−ρ) 时恢复对数权重，在严格大于时有实际正源同律反例；等号尚未解决。新构造分别抵消真实两清晰分量与交叠场，不需额外测量。两种不同几何阈值分别控制立方和对数权重；非所有非多项式目标的完整分类。[正归一化对数仿射目标单标签最少数](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_POSITIVE_LOG_TARGET_MINIMAL_ONE_LABEL.md)数学审核通过，严格两侧 0 或 1，等号不判最少。

**[硬环形对数权重临界等号](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_CROSS_TOUCHING_EXACT_POSITIVE_ALIAS.md)已数学和物理双复审完成**：同一封闭谱支撑内的有界密度、无额外平滑宽度或端点原子，真实三光学分量同时抵消，常数/线性/立方保持而对数目标不同。因此指定已知硬环形模型对数权重恰在 U/L<(1+ρ)/(1−ρ) 可辨识，等号及以上不可辨识。该几何尺度与立方阈值不同。[立方及对数双目标的标签对照](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CUBIC_LOG_FULL_FIELD_ONE_VS_FINITE_JETS_TWO_LABELS.md)双复审：固定例子，完整场一个谱分区标签足够，有限中心喷流则最少两个自由设计标签；不是所有谱段的全局分类。[固定对数窗口实际统计界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_CROSS_COLLAR_LOG_ACTUAL_RATES.md)数学复审通过，仅额外避开清晰边缘子窗口时上下界匹配对数阶，临界逼近率未定。新结果均非设备性能或实测。

## 最新核心结果：整个可积目标权重的信息空间

[硬环形完整可积权重分类](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_COMPLETE_INTEGRABLE_TARGET_ROW_SPACE.md)与[相位核心完整可积权重分类](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_COMPLETE_INTEGRABLE_TARGET_ROW_SPACE.md)均数学、物理双复审。不只多项式：已知模型、正谱密度和固定紧源储备下，对每个实可积权重，硬环形精确可辨识空间为 1,s，加上当 ρU<L 时的 s³，以及当 U/L<(1+ρ)/(1−ρ) 时的 log(s/s_ref)；两个阈值独立且等号均为不可辨识方向。相位核心只保留 1,s 与受分界限制的 s³。分布意义 ODE 证明不在上述空间的任何权重都存在实际正源反例，但非负归一化权重才称所选中心协方差；一阶原始矩的未知色中心条件另列。不是任意光瞳或实际噪声下的完整恢复保证。固定严格对数窗口的真实计数上界和物理审查已完成。

## 新增：严格信息空间推导出测量设计与实际计数差异

[固定区间谱标签完整权重分类](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_INTERVAL_PARTITION_COMPLETE_L1_ROWS.md)数学、物理双复审：每个分组的严格分界决定该组权重空间，联合立方/对数目标的区间分区最少附加标签数为 floor(log(U/L)/log R)，R=min(1/ρ,(1+ρ)/(1−ρ))。只适用于连续区间分区设计、不是全部掩膜最优。[固定同一分区的有限中心展开](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_INTERVAL_LABELS_FINITE_JET_OBSTRUCTION.md)仅恢复分段仿射权重，和完整光学场严格不同。

[实际对数端点标签统计阶](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ACTUAL_LOG_TAG_SUBPOWER_RATE.md)与[临界附近未标记实际计数下界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_NEAR_CONTACT_ACTUAL_COUNT_LOWER.md)均双重复审：[相同入射预算统计分离](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_CONTACT_SAME_ADMITTED_BUDGET_TAG_SEPARATION.md)由已复审定理组合，若 nδ² 有界，则有标签的风险收敛至零，未标记即使适应性采样仍有正风险下界。比较真实归一化入射计数，不代表上游通光量、曝光成本或者实测剂量。[投稿范围和文献对照](focused_shear/manuscript/AUTHOR_COMPLETE_L1_AND_ACTUAL_COUNT_PRIOR_ART_TRIAGE.md)已列出需再核查的优先权问题。
[相同入射预算的独立物理范围复审](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_CONTACT_SAME_ADMITTED_BUDGET_TAG_SEPARATION_INDEPENDENT_PHYSICAL_AUDIT.md)通过；[新增环形光学一手文献定向核查](focused_shear/manuscript/AUTHOR_PRIMARY_PRIORITY_HARD_ANNULAR_COMPLETE_L1_FOLLOWUP.md)在已审阅文献片段未找到等价完整定理，但仍不宣称首创。

## 临界点的正则性分层（已双复审）

[联合临界点正则性分类](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_JOINT_CONTACT_ENDPOINT_REGULARITY_CLASSIFIER.md)在 ρ=√2−1、U/L=√2+1 的同一已知硬环形模型：任意固定有限阶 C^k 条件，在有正源储备的共同宽先验中仍允许立方与对数目标独立变化的同律正源族。[对数权重单端点无穷可微恢复](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_CONTACT_WEIGHTED_CINFTY_ENDPOINT_RECOVERY.md)要求实际有效加权源差 qΔu 在一端 TV 意义全阶可微（不要求导数相同或全阶零）；此时对数恢复，但立方仍可能不唯一。[立方权重单端点全阶 TV 平坦恢复](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CUBIC_CONTACT_ONE_TV_FLAT_ENDPOINT_RECOVERY.md)要求任一端点实际源差全阶平坦，该联合临界已可同时恢复两方向。限制的是相关源对及指定先验，不是所有源；不是有限剂量或实际设备稳定性保证。

## 临界点统计难度与有限标签的新结果

[对数临界点移动源统计下界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_NEAR_CONTACT_FIXED_ORDER_MOVING_SOURCE_LOWER.md)双复审通过：对每个固定 m，可构造保持真实正源和实际 HIT/MISS 计数的近同律反例，使一致性要求 nδ^(2m)→∞。因此几何窗口随样本数任何固定幂次缩小都不能保证一致恢复。[实际 iid 上界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_NEAR_CONTACT_IID_SHRINKING_COLLAR_UPPER.md)给出保守充分条件 δ loglog n→∞；二者尚不匹配，未称最优速率。[分数阶正则性精确反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_CONTACT_EXACT_FRACTIONAL_ENDPOINT_ALIAS.md)对每个有限 k 都存在实际有效加权源差严格 C^(k,1/2) 的反例，不能仅凭有限 Hölder 光滑性确保对数恢复。
[非连续有限步二值光谱标签](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_MASK_CUBIC_WIDTH_OBSTRUCTION.md)双复审：谱宽 Q≥ρ^(-2) 时任何这种二值设计均不能恢复立方目标，不是任意可测掩膜或一般非二值标签定理。[三项人类复核高价值主张](focused_shear/manuscript/AUTHOR_THREE_HIGH_VALUE_CLAIMS_HUMAN_REVIEW_TRIAGE.md)：完整目标权重分类、实际同入射预算标签的统计能力差异、端点正则性的严格适用范围。

[两种瞳孔的解析源临界反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CLEAR_CONTACT_ANALYTIC_PROFILE_ALIAS.md)及[相位核心对应证明](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_CLEAR_CONTACT_ANALYTIC_PROFILE_ALIAS.md)已双复审：已知正解析谱密度下，实际条件源即使全带解析也仍可有立方歧义。与全阶端点实际相等的限制区分。[显式阶数依赖统计下界账本](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_NEAR_CONTACT_UNIFORM_ORDER_LOWER_LEDGER.md)已双复审，反例幅度随构造阶数下降，目前该账本并非最优统计速率。[非二值连续标签](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CONTINUOUS_LOG_TAG_PARTIAL_POSITIVE_AND_SUMMARY_BARRIER.md)在立方本可恢复的情况下可用一个对数标签同时完成两目标；双目标都缺失时独立矩摘要方法存在障碍，不等于完整场不可辨识。[物理目标权重溯源](focused_shear/manuscript/AUTHOR_PHYSICAL_CHROMATIC_TARGET_WEIGHT_GROUNDING.md)区分常规同滤波带光子协方差（可辨识对照组）、能量加权形态（在固定 s∝λ 模型中 1/s 不可辨识）和其他滤波带透过率比值（须独立校准，不能直接转移给实际望远镜）。

## 关键新进展：统计定量界与实际色梯度先验

[显式变阶统计下界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_NEAR_CONTACT_SELECTED_ORDER_ACTUAL_RISK_LOWER.md)已双复审：X=log n/(log(1/δ)+loglog n)，未标记风险下界 c exp[−C(1+X)log(2+X)]，在共同均匀谱密度先验下若 log(1/δ)≫(loglog n)^2，标记与未标记的真实同入射风险之比趋于零。这里下界可以趋零，并非所有亚多项式窗口都不一致，仍未得到最优速率。[固定复解析 TV 范数限制](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CLEAR_CONTACT_ANALYTIC_TV_ENVELOPE_ALIAS.md)也通过双复审：B>1 有严格留量的实际解析源仍可歧义；精确 B=1 的复 TV 单位质量约束迫使条件源形态恒定。
[已知两成分色梯度](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_KNOWN_TWO_COMPONENT_COLOR_MIXTURE_IDENTIFICATION.md)是重要的物理对照：在广泛源族发生立方和对数双歧义的同一几何，已知准确谱混合系数且空间形态未知、紧支撑时，单个普通宽带光学场在数学上可以辨识两个空间成分的完整分布，并恢复任意可积权重的目标。这是不同先验，不代表实际已知星系谱组分或有限计数可稳定反演。[一手文献模型依据](focused_shear/manuscript/AUTHOR_PRIMARY_KNOWN_COLOR_MIXTURE_MODEL_CONTEXT.md)与[物理意义说明](focused_shear/manuscript/AUTHOR_KNOWN_COLOR_MIXTURE_RESTRICTIONS_SCOPE_UPDATE.md)已整理；三成分结果仍待审查。
[固定连续对数标签联合完整场反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_AFFINE_LOG_TAG_JOINT_CUBIC_ALIAS.md)数学、物理双复审：固定 rho=.25、谱带[1,5]和对数仿射标签，即使记录完整真实 T/O/M 光学场仍存在立方目标不同的正源同律。此结论只针对该固定标签，不否定其他连续设计。

## 三成分与更强的实际统计充分界

[已知三成分色梯度的完整分布恢复](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_KNOWN_THREE_COMPONENT_ACTUAL_BRANCH_IDENTIFICATION.md)已双复审。仍在原先两个目标方向都歧义的同一几何（ρ=.5，[1,3]），固定已知正二次谱混合系数可以经实际交叠光学分量的饱和退出点得到第三独立行，恢复三个未知紧支撑空间分布。这是原始普通宽带观测本身的精确信息，而非测量第三个谱通道或已知空间模板；真实有限光子误差另研究。
[频率测试与等式轮廓积分的实际 iid 上界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_NEAR_CONTACT_FREQUENCY_TEST_CONTOUR_UPPER.md)双复审：利用实际方形像元场导出测试积分，在不新增光谱源正则性或傅里叶测量的情况下，充分条件改进到 d² log n/loglog n→∞。仍非最优界。[方法极限](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_LOG_NEAR_CONTACT_FREQUENCY_TEST_TANGENT_METHOD_BARRIERS.md)只约束特定绝对尾项和有界全纯解析延拓步骤，不能称光学统计下界。

## 四成分恢复、两成分实际有限计数和源模型失配

[四成分已知谱混合系数完整恢复](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_KNOWN_FOUR_COMPONENT_ACTUAL_BRANCH_IDENTIFICATION.md)双复审：固定 ρ=.4、谱带[1,3]，宽先验的两个分界均失败，但已知正三次谱系数下，普通宽带场解析导出的清晰分支边界差提供第四行，独立性由凸性证明，四个未知紧支撑空间成分完整恢复。不是普遍秩上限。[已知两成分实际 iid 有限计数上界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_KNOWN_TWO_COMPONENT_ACTUAL_IID_MOMENT_SCORE_UPPER.md)双复审：同一真实 HIT/MISS 计数记录，用明确有限线性权重估计任意非负归一化目标协方差，同时保留真实计数；给出亚幂次上界但未称最优。[近仿射色梯度先验的校准误差](focused_shear/manuscript/SCIENCE_AFFINE_COLOR_MOMENT_PRIOR_CALIBRATION_DETERMINISTIC_DEBIT.md)确定性上界经数学复审：未知但真正仿射的条件矩足以恢复目标，固定两成分残差 η 引入可显式控制的误差，而非宣称不可约偏差。另已双复审[立方加对数标签的端谱段限制恢复](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_COMBO_TAG_ENDPOINT_UNION_RESTRICTED_RECOVERY.md)，仅在实际两源差异限制于两端谱段时恢复，完整全宽先验仍未解决。
[三段谱局部构造障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_COMBO_TAG_THREE_BAND_LOCAL_METHOD_OBSTRUCTION.md)双复审，只排除依赖同一任意紧支撑测试函数的特定局部向量构造，不排除任意非局部反例，不作全宽谱目标恢复结论。

## 五成分固定模型、真实计数下界以及公开数据校准门槛

[五成分已知谱混合的固定光学模型](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_KNOWN_FIVE_COMPONENT_SEPARATED_BRANCH_IDENTIFICATION.md)双复审，ρ=.5、谱段[1,4/3]的严格分离几何中，已知正四次多项式谱系数、五个未知紧支撑空间概率分布，经同一普通场的解析分支可精确恢复五个成分；不代表任意五成分、秩上限或有限光子误差。[两成分同形态子类的实际统计下界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_KNOWN_RANK_TWO_TIED_ACTUAL_ADAPTIVE_QUARTER_LOWER.md)双复审：合成真实归一化 OTF 满足正性，适应性真实 H/M 计数风险至少为 n^(-1/4) exp[−C log n/loglog n]。由子类包含可给全两成分模型下界，但仅同形态子类有相应主指数上界；全两成分最优统计阶未解。[独立公开数据校准门槛](focused_shear/manuscript/AUTHOR_PUBLIC_INDEPENDENT_LOW_RANK_CALIBRATION_GATE.md)仍 HOLD，CANDELS 多波段组分通量和 MaNGA 是可检验候选，尚未证实已知谱系数和联合不确定性，更不是实际设备验证。

[已知谱混合系数的确定性误差界](focused_shear/manuscript/SCIENCE_KNOWN_COMPONENT_FRACTION_CALIBRATION_SENSITIVITY.md)双复审：直接矩误差、已知目标权重偏差、独立核定的推断解析分支值误差分开计算；非中心分支需要固定区间与真实紧支撑候选拟合才有 DC 矩连续性界，不表示从有限真实观测容易获得该误差。[固定组合标签非局部二阶构造障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_COMBO_TAG_NONLOCAL_DEGREE_TWO_MELLIN_OBSTRUCTION.md)只排除特定二次径向多项式源差模型，不排除高阶或任意源。[CANDELS 独立验证预锁](focused_shear/manuscript/AUTHOR_CANDELS_GOLD_AFFINE_COMPONENT_SCREEN_PRELOCK_HOLD.md)与[CALIFA/SDSS 数据准入](focused_shear/manuscript/AUTHOR_CALIFA_SDSS_INDEPENDENT_TEMPLATE_CALIBRATION_GATE_HOLD.md)仍 HOLD：前者跨谱段联合拟合造成伪留出，后者 SDSS 参与数据校准，有关联误差未核定，均未拟合或选对象。真实仪器结果仍未宣称。
[未知仿射混合系数的实际源分布辨识与分解自由度](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_UNKNOWN_AFFINE_MIXTURE_IDENTIFIED_CONDITIONAL_GAUGE.md)双复审通过：即使仿射系数未知，只要已知 q、实际条件源在固定仿射空间且满足紧支撑和单位质量等前提，同一普通宽带场在精确意义仍辨识实际条件分布和所有已知权重目标；命名的物理成分可通过正的混合变换出现不同分解。不能推广为任意未知谱系数或分解依赖目标。

## 本轮重要统计突破：全两成分先验的真实多项式收敛上界

[完整已知两成分真实 iid 统计上界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_KNOWN_RANK_TWO_ACTUAL_ALGEBRAIC_MOMENT_UPPER.md)数学/物理双复审：通过实际普通场的局部解析反演与多项式矩对偶，在不添加额外谱标签或傅里叶测量的前提下，证明存在固定正指数的 n^(-β/2) 协方差 RMSE 上界（β<1/(K+1)，固定有限 K 由证明给出，未算出最优数值）。这严格强于先前全两成分亚幂次充分上界，但与同形态子类的近四分之一指数下界仍未匹配。
[固定 P2/P3 实际多项式条件分布的辨识](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_P2_P3_CONDITIONAL_MEASURE_IDENTIFICATION.md)双复审：两个固定重叠几何中，实际条件源的已知多项式空间（不仅仅是矩的多项式）足以精确恢复真实条件分布，即使命名成分分解未知且可能不唯一。不是任意未知谱系数或有限噪声稳定性。[固定组合标签三阶非局部构造障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_COMBO_TAG_NONLOCAL_DEGREE_THREE_MELLIN_OBSTRUCTION.md)仅排除该模板。[论文主线取舍](focused_shear/manuscript/AUTHOR_SINGLE_THEORY_PAPER_PRIORITY_AFTER_LOW_RANK.md)建议聚焦完整目标信息空间、同入射资源统计比较和源先验资格说明；不宣称投稿已准备完成或首创。

## 作者准备与人类复审入口

[拟论文标题、摘要、概念图与定理顺序](focused_shear/manuscript/AUTHOR_CORE_PAPER_TITLE_ABSTRACT_FIGURE_THEOREM_ORDER.md)、[四条主张逐项证据表](focused_shear/manuscript/AUTHOR_ABSTRACT_TITLE_FOUR_CLAIM_PROOF_CITATION_MAP.md)和[容易产生误解的审稿措辞保护](focused_shear/manuscript/AUTHOR_THREE_REVIEWER_MISREADINGS_COPY_GUARDS.md)已整理。推荐题名 *Target-specific information limits in broadband diffraction imaging*。投稿前请参考[人类独立证明检查清单](focused_shear/manuscript/AUTHOR_CORE_PAPER_HUMAN_PROOF_REVIEW_CHECKLIST.md)和[五个关键证明的可证伪复现门槛](focused_shear/manuscript/AUTHOR_HUMAN_REFEREE_FIVE_NONTRIVIAL_PROOF_HANDOFF.md)、[PASS/HOLD 复核状态](focused_shear/manuscript/AUTHOR_SINGLE_PAPER_PACKET_FINAL_CONSISTENCY_PASS_HOLD.md)；不意味着已完成实际投稿或独立人类优先权复核。
[近多项式源模型的真实光学及目标误差转移](focused_shear/manuscript/SCIENCE_APPROXIMATE_POLYNOMIAL_SOURCE_TV_ACTUAL_FIELD_TARGET_TRANSFER.md)双复审，在独立已知源 TV 偏差下分开控制单次真实 H/M、目标协方差和已有统计保证的传播，不可由观测接近直接推断源接近。[固定组合标签四阶构造边界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_COMBO_TAG_DEGREE_FOUR_FORCED_MODE_METHOD_SCOPE.md)数学复审通过但仍有耦合自由模式未解，停止该方法升阶，不宣称普遍恢复。

## 先验偏差并非只有算法误差：精确同律稳健半径

[近仿射真实源的精确立方协方差歧义半径](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_APPROXIMATE_AFFINE_PRIOR_EXACT_LINEAR_CUBIC_RADIUS.md)已数学及物理双复审。固定宽带模型中，真实源若只需距某个未知正的紧支撑仿射先验 ε（概率 TV 距离），即使完整无噪声光学场也不可避免有 cε 级的立方加权目标歧义；同时真实已辨识的 1,s 矩给出 Cε 上界。反例完全同律，非算法近似误差；已经可辨识的权重没有这一歧义下界。[合并真实有限计数上下界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_APPROXIMATE_AFFINE_PRIOR_ACTUAL_COUNT_BOUNDS.md)另双复审，模型偏差下界与有限光子统计下界取最大、上界为偏差加统计项；尚未匹配联合最优界。这使理想低秩先验有了定量稳健性边界，而不是非黑即白的辨识结论。
[物理能量与真实入射谱带目标的最少标签数](focused_shear/manuscript/SCIENCE_KNOWN_ANNULAR_PHOTON_ENERGY_BAND_MINIMAL_LABEL.md)双复审：在指定两种校准瞳孔的宽先验中，常规光子形态零标签可恢复；若已知真空波长与 s 成比例且 q 为真实入射光子谱，辐射能量加权形态，以及真正的适当入射子谱带选择形态，各自恰需一个理想附加 HIT 标签。给出合法同入射标签与已知校准误差界，不代表现有真实滤波器、常规观测剪切或实测剂量。

## 谱带越窄，真实总入射预算的必要条件

[理想谱带标签的精确一致性分界](focused_shear/manuscript/SCIENCE_SHRINKING_TRUE_BAND_PERFECT_TAG_CONSISTENCY_THRESHOLD.md)双复审：指定固定校准瞳孔、宽广可独立变动的色源族、真实入射谱带质量 m_B→0 时，恰需 n m_B→∞ 才能实现均匀一致恢复（适应性采样必要、固定 iid 充分）。n 是全部真实入射光子数，不是实际检测保留标签数。必要下界通过实际同律耦合事件和固定目标协方差差证明。[真实能量/谱带加权估计器](focused_shear/manuscript/SCIENCE_ENERGY_BAND_ACTUAL_IID_WEIGHTED_SCORE_COVARIANCE_UPPER.md)给出充分统计上界，[直接标签族的实际方差比较](focused_shear/manuscript/SCIENCE_ENERGY_BAND_DIRECT_AFFINE_TAG_BLACKWELL_SCORE_VARIANCE.md)只针对已校准直接仿射标签的原始分数，不是任意掩膜最优。
[两成分正幂次证明的保守显式常数](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_KNOWN_RANK_TWO_EXPLICIT_CHEBYSHEV_DEGREE_CERTIFICATE.md)双复审给出 K=2^34 的刻意宽裕证明阶数，不能视为实用剂量或最优指数。[真实计数的模型偏差传播](focused_shear/manuscript/SCIENCE_RANK_TWO_ACTUAL_MODEL_DEBIT_KL_HELLINGER_ROBUST_FIT.md)在两种真实 HIT/MISS 概率有共同正下界时给出 O(nε²) KL 控制及模型拟合误差/直接矩误差的不同传播方式，不是一般 TV 到 KL 的转换。
[固定已知谱带标签泄漏的一致性分界](focused_shear/manuscript/SCIENCE_SHRINKING_TRUE_BAND_FIXED_INTERIOR_LEAKY_TAG_CONSISTENCY.md)双复审：当带外误标概率 u 与带内标记概率 v 固定且 0<u<v<1，真实宽带光学模型的谱带形态一致恢复恰需 n m_B²→∞，理想标记则为 n m_B→∞。这里的稀有类别计数幂次在经典已知误分类统计中早有先例，贡献是指定光学物理源的协方差、真实 T/O/M 观测和适应性下界与 iid 充分性证明；[相关先例](focused_shear/manuscript/AUTHOR_PRIMARY_RARE_CLASS_MISCLASSIFICATION_COUNT_SCALING_COMPARATOR.md)。未宣称任意变化泄漏或实际滤波器性能。

## 新关键结果：一般已知双级标签的真实一致性判据（硬环形）

[任意可测缩小谱带的普通光学同律正源和双级标签一致性分界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_SHRINKING_BAND_ARBITRARY_TWO_LEVEL_CONTRAST_THRESHOLD.md)已通过三份独立数学审查与独立物理范围审查。指定固定校准硬环形宽源先验，真实已知谱带质量 m→0，标签在带内概率 v、带外 u，已知 d=v−u>0（允许趋零），a=u+md。均匀一致恢复目标协方差的充要真实入射条件是 n m²d²/[a(1−a)]→∞。关键不是假设普通图像没有信息，而是构造正源对使完整普通光学场严格相同、所选谱带协方差差异固定，真实 T/O 对比差只随 d 衰减，MISS 完全相同。必要性适用于规定的适应性策略，充分性使用同一真实计数的固定 iid 估计。不是任意掩膜、未知校准或最优误差速率，也不是一般稀有类别统计规律的首创。相位核心的独立证明仍在审查。此前[有界非退化标签变泄漏分界](focused_shear/manuscript/SCIENCE_SHRINKING_TRUE_BAND_GUARDED_VARIABLE_LEAKAGE_THRESHOLD.md)及[分界证明图谱](focused_shear/manuscript/AUTHOR_BAND_TAG_CONSISTENCY_BOUNDARY_PROOF_MAP_UPDATE.md)仍可作为更简洁的推论与适用范围解释。
[相位核心瞳孔的独立证明](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_SHRINKING_BAND_ARBITRARY_TWO_LEVEL_CONTRAST_THRESHOLD.md)也已通过数学和物理双审：使用其自身三阶实际弱算子和显式 DC 转置逆，构成真实普通场严格等同的正源反例。因此，在这两个分别校准的宽源模型中，上述已知两级标签对比度条件均成立；并非任意相位瞳孔、未知标签或实际器件的普遍定律。

## 统一任意有限多类别已知谱带标签的信息量条件

[已知有限多类别标记通道的精确一致性判据](focused_shear/manuscript/SCIENCE_KNOWN_ANNULAR_FINITE_BAND_MARK_CHANNEL_EXACT_CONSISTENCY.md)已数学/物理双复审：固定这两种校准瞳孔及宽源先验，已知带外、带内标记概率向量 u、v，实际带内入射质量 m，令 a=(1−m)u+mv、D=Σ_(a_i>0)(v_i−u_i)²/a_i。每次真实入射仅一个互斥 HIT 类别或 MISS（即便类别数 K_n 变化），均匀一致恢复指定谱带的预光学协方差恰需 n m² D→∞。有显式最小加权范数直接解码分数及 V=1+1/(m²D) 方差上界；真实普通完全同律正源提供必要性，实际 iid 给充分性。D 的经典混合分布 Fisher 信息来源已明确引用，[统计先例](focused_shear/manuscript/AUTHOR_PRIMARY_FINITE_CLASS_CHANNEL_FISHER_INFORMATION_COMPARATOR.md)。该结果不是一般信息论指标首创、未知任意谱掩膜定理、最优有限误差或硬件推荐。
[谱带标签校准误差与精确重新解码](focused_shear/manuscript/SCIENCE_KNOWN_SHRINKING_BAND_TAG_CALIBRATION_REDECODE_DEBIT.md)双复审：在真实同一光学空间核和已知预窗口质量下，名义 vs 实际标签导致的确定性协方差偏差可控制为 3R²∫q|h−h0|/(md)，已知实际两级标签常数可重新解码，只有平均标签质量正确不足以保证形态不偏。多标签最小解码分数极差以 TV(u,v) 决定，是校准敏感度界，非最小散粒噪声或不可避免误差结论。
[一般已知可测标签通道的严格延伸](focused_shear/manuscript/SCIENCE_KNOWN_ANNULAR_STANDARD_BOREL_BAND_MARK_CHANNEL_EXACT_CONSISTENCY.md)数学、物理双复审：已知带内/带外 HIT 标签概率测度 V、U，可以是连续、离散或奇异的；令 a=(1−m)U+mV、D=∫(dV/da−dU/da)^2 da，两个指定瞳孔的实际同一入射计数一致性充要条件仍为 n m²D→∞。每次入射只有一个已知校准标记或 MISS；该定理不证明连续标签硬件可实现，也不泛化到任意逐颜色变化的未知标记通道。

[真实标签校准误差鲁棒性与名义计数方差之间的精确权衡](focused_shear/manuscript/SCIENCE_KNOWN_FINITE_BAND_MARK_ROBUST_DECODER_EXACT_TRADEOFF.md)双复审通过：已知有限互斥标记通道中，最小加权二阶分数与最小解码极差仅当归一化对比度在两组各自相同时一致；一般可构造精确的极差线性下降、名义二阶矩二次增长的权衡。实际标记误差 η 产生二阶矩和确定性目标偏差的不同界；这不是整体风险或实际硬件的普遍最优策略。
[两个选定谱带共同估计](focused_shear/manuscript/SCIENCE_KNOWN_ANNULAR_TWO_BANDS_DIRECT_GRAM_AND_DIRECTIONAL_LOWER.md)数学、物理双复审：已知三组互斥标签的直接分数 Gram 矩阵给出充分条件，但真实普通同律正源的两谱带响应各依赖光学算子，适应性下界由实际 L(p)ᵀGL(p) 控制，不能仅由直接矩阵最小特征值推出必要性。完整光学场可能含有标签矩阵遗漏的额外结构；并非额外真实测量。
[直接标签矩阵秩不足，但真实完整场仍可恢复两谱带](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_UNION_TAG_SINGULAR_GRAM_FULL_FIELD_RECOVERY.md)已双复审：指定相位核心瞳孔及分离谱带，只用一个并集 HIT 标签，直接分数矩阵始终秩一；严格实际空间频率分离窗口仍能辨识低谱带原始矩，并从并集原始矩中恢复高谱带。固定谱带一致性及预先确定的缓慢缩窄序列已证明，直接标签秩满并非普遍光学必要条件。尚无该证明的显式缩窄速率，不推广到全部系统。

## 两谱带同一并集标签的定量恢复

[相近质量且固定分离谱带的精确一致性分界](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_UNION_TAG_COMPARABLE_BAND_ACTUAL_COUNT_THRESHOLD.md)由三份独立数学及一份物理审查通过。仍是已知相位核心模型，只需一个并集 HIT 标签，两个目标质量 m1,m2 相近且谱带固定分离；实际光学窗口和有界解析延拓给出真实 iid 估计，实际无带入射耦合给出适应性必要下界。因此同时一致恢复恰需 n(m1+m2)→∞，直接标记矩阵依然秩一。这不是任意不等质量或缩小光学窗口的结论。
[校准有偏产生有符号非单位解码权重的实际统计充分界](focused_shear/manuscript/SCIENCE_FINITE_BAND_CHANNEL_CALIBRATION_SIGNED_SCORE_ACTUAL_IID_UPPER.md)双复审：真实同一次互斥标记计数，经已知名义解码产生确定性偏差，Lη→0 且 n/(Q+L²η)→∞ 足以一致恢复；数学上的 Jordan 正负分解不增加测量。Q 是保守名义分数二阶矩上界，L 是分数极差，η 是独立给出的标签校准误差。无必要校准容限或硬件性能结论。
[两个选定谱带的联合直接权重校准误差界](focused_shear/manuscript/SCIENCE_TWO_BANDS_GROUNDED_GRAM_DECODER_CALIBRATION_ACTUAL_JOINT_UPPER.md)数学物理双复审，使用同一真实互斥记录的向量权重和协方差矩阵，标记校准 TV 误差分别产生确定性联合目标偏差与随机二阶矩修正。只给出正定直接 Gram 情形的充分条件，不能否定奇异 Gram 下完整光场的恢复能力。

## 不等质量双谱带与并集标签泄漏

[不等入射质量、固定分离谱带的真实计数上下界](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_UNION_TAG_UNEQUAL_BAND_ACTUAL_COUNT_BOUNDS.md)双复审：w=min(m1,m2)，m=m1+m2，局部真实正源普通场同律反例证明 N*=n w²/m→∞ 为必要条件；现有线性实际估计需要同时满足 log(m/w)=o(log N*/loglog N*) 才有充分保证。两边尚未匹配，不能声称一般最优分界。固定质量无关线性分数的特定偏差障碍不等于所有非线性估计不可能。
[并集标签谱泄漏下的真实 iid 鲁棒上界](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_UNION_TAG_SPECTRAL_LEAKAGE_ROBUST_IID_UPPER.md)双复审：独立给定的实际标签校准误差 η 经真实空间场、固定节点及解析延拓传播；没有假定泄漏后实际光学场仍具有理想谱带隔离。相近质量时 η/m→0、nm→∞ 是充分条件，不宣称实际硬件可达容限或不可避免误差。

## 固定有限多个严格分离谱带：一个并集标记

[精确递推完整截断场恢复](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_FIXED_SEPARATED_UNION_SEQUENTIAL_EXACT_CLIPPED_FIELD_RECOVERY.md)数学与物理复审均通过；完整精确光场相减不等于有限原始矩相减，也不提供含噪场重建。
[三个谱带实际真计数证明](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_THREE_WINDOWS_UNION_ACTUAL_COMPARABLE_COUNT_BOUNDARY.md)及[固定有限 K 谱带推广](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_FIXED_FINITE_WINDOW_CHAIN_COMPARABLE_ACTUAL_COUNT_BOUNDARY.md)均通过数学与物理独立复审。在已知相位核心模型、固定严格窗口及可比入射质量的条件下，只用一个并集 HIT 标记，实际 iid 恢复和适应性必要下界给出同一一致性分界 nΣm_i→∞。每一级只在确实活跃的解析域中相减，不要求额外测量；直接标记矩阵秩仍为一。不可推广到任意越来越多波段、闭合间隔、不等质量或实际设备性能。
[主论文优先级冻结地图](focused_shear/manuscript/AUTHOR_V99_FINAL_CLAIM_PRIORITY_AND_REMAINING_DEPENDENCIES_FREEZE_MAP.md)保留三项中心论证和人工复现、优先权查证待办；本阶段只更新附加定理审查状态。

## 不等质量的真实统计障碍与硬环形瞳孔推广

[即使 N*=n w²/m 发散仍不能一致估计的反例](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_UNION_UNEQUAL_MASS_ACTUAL_COUNTEREXAMPLE_DIVERGENT_NSTAR.md)通过两份独立数学和物理审查。在固定有界探测区域内，强谱带的正源扰动可抵消弱谱带实际记录到任意精度，弱谱带协方差差距却固定；选择足够小的已知质量比后，完整适应性记录也趋于不可区分。因此 N* 发散本身并非普遍充分条件，障碍不局限于线性方法。未给出质量比必要衰减率。
[硬环形瞳孔固定有限链推广](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_FINITE_UNION_TAG_CHAIN_CROSS_SATURATION_GUARD.md)双复审：需更严格的真实交叉重叠饱和门槛 cρ=min(ρ,(1−ρ)/2)，相邻波段 u_i<cρ·l_(i+1)。固定有限窗口、入射质量相近时，一个并集 HIT 标签依旧得到必要且充分的一致性准则 nΣm_i→∞。较宽松相位核心门槛不能直接套用，但不代表其他硬环形方法不可能。
[相关单记录傅里叶解复用文献](focused_shear/manuscript/AUTHOR_SINGLE_UNION_HIT_SPATIAL_FREQUENCY_DEMULTIPLEXING_PRIMARY_SCOPE.md)明确已有空间载频、散斑解复用与有限源解析延拓。仅限已核查文献段落，不能作为优先权认证。

## 明确多项式反例与额外光谱标记的统计分界

[显式多项式质量失衡反例](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_UNION_POLYNOMIAL_UNEQUAL_MASS_ACTUAL_CAUSAL_INCONSISTENCY.md)数学与物理双复审：在固定已知相位核心瞳孔和单位像素模型下，M=n^(-1/4)、w=n^(-1/2)，虽然 N*~n^(1/4) 发散，真实适应性记录 KL 仍趋零，而弱带协方差差距固定。不是只靠极端无定量的质量比。
[额外一个强带专用 HIT 类别的匹配一致性分界](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_UNEQUAL_BANDS_ACTUAL_STRONG_GUARD_MATCHED_COUNT_BOUNDARY.md)经过三份数学与物理复审：已知强带标记概率 α 有固定正下界时，n w²/[w+(1−α)M]→∞ 为必要且充分条件。每个真实入射只产生一个互斥标记或 MISS，不增加光子。
[任意预设计数相关消失标记概率的反例](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_VANISHING_COUNT_SCHEDULED_GUARD_ACTUAL_OBSTRUCTION.md)双复审：α_n N*发散是直接分数充分条件，但每个预设 α_n→0 都存在不等质量序列令 N*发散仍失败；不代表任意质量依赖策略不可能。
[指定多项式质量序列的精确分界](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_POLYNOMIAL_IMBALANCE_VANISHING_GUARD_MATCHED_COUNT_BOUNDARY.md)双复审：w=n^(-1/2)、M=n^(-1/4) 时一致性恰需 α_n n^(1/4)→∞；若 α_n=n^-b（b≥0），则 b<1/4 才成立。这不是全体质量序列的普适相图。

## v103：光学分量、截止区间与对数补充信息

本批证明均有独立数学与物理范围复审；尚无人工同行审查或真实仪器验证。原本无标签的完整 L1 行空间定理不变，以下是有一个真实并集 HIT 标记的补充结果。
- [相邻窄带外侧隔离及真实计数](focused_shear/manuscript/SCIENCE_TWO_NARROW_WINDOWS_OUTER_ONLY_COLLAR_COMPARABLE_COUNT.md)及[外支完整信息仍不足判定内支](focused_shear/manuscript/SCIENCE_OUTER_CLEAR_AND_AGGREGATE_DO_NOT_IDENTIFY_INNER_BRANCH.md)。
- [相位核心的联合截止簇精确秩条件](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_FIXED_EDGE_CLUSTERS_EXACT_RANK_SUFFICIENCY.md)及[定量独立前缀真实计数](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_CUMULATIVE_PREFIX_COMPARABLE_ACTUAL_COUNT.md)：固定簇几何，满列秩、质量相近时一致性恰需 nΣm_i→∞。图论[提取秩不足实例](focused_shear/manuscript/SCIENCE_QUADRATURE_CORE_CLUSTER_WEIGHTED_GRAPH_RANK_AND_FAILURE.md)不意味着完整光场不可辨识。
- [硬环形部分混合重叠精确行](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_MIXED_CROSS_GAP_LIP_AVERAGE_EXACT_RANK.md)及[固定复路径真实计数](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_MIXED_GAP_COMPLEX_PATH_COMPARABLE_ACTUAL_COUNT.md)：在非零频率先平均解析分支，再到零频，不在奇点单独估计对数。
- [对数差额外行](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_PARTIAL_CROSS_LOG_COEFFICIENT_EXTRA_ROW.md)及[固定绕行真实计数](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_LOG_MONODROMY_AUGMENTED_RANK_ACTUAL_COUNT.md)：利用同一真实标记记录推断的新源行。特殊阻塞比平均行秩亏仍可[精确恢复](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_SPECIAL_OBSTRUCTION_EXACT_LOG_ROW_RESCUE.md)；在已知校准的小区间中[统一真实统计上界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_KNOWN_RHO_BRACKET_UNIFORM_MONODROMY_UPPER.md)不含平均行逆的奇异放大，但不代表未知参数鲁棒性。
- [三谱带增广秩不足方法实例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_THREE_WINDOW_AUGMENTED_RANK_METHOD_FAILURE.md)实际可借助[完整精确清晰/交叉分量分离](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_EXACT_CLEAR_CROSS_SPLIT_THREE_WINDOW_RESCUE.md)复原全部目标。[更强的分量堆叠秩充分条件](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_EXACT_SEPARATED_COMPONENT_STACKED_RANK.md)及[固定集合一致性与截断场尖点](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_SET_COMPACTNESS_AND_CLIPPED_CLEAR_CUSP.md)仅保证固定集合或预定慢缩窄的定性一致性，不把精确分离当成已证有限噪声重建速率。
- [可计算的匹配标记协方差置信证书](focused_shear/manuscript/SCIENCE_MATCHING_CUBIC_LOG_ACTUAL_DIRECT_TAG_CONFIDENCE_CERTIFICATE.md)和[固定几何符号化有限偏差/权重界](focused_shear/manuscript/SCIENCE_MATCHING_CUBIC_FIXED_GEOMETRY_EXPLICIT_ANALYTIC_BIAS_WEIGHT_CERTIFICATE.md)提供确定性偏差与光子噪声的独立核算方式，未评估实际数字或实用曝光。
- [核心证明人工核查清单](focused_shear/manuscript/AUTHOR_COMPLETE_L1_INDEPENDENT_HUMAN_PROOF_GAPS.md)、[校准方法适用边界](focused_shear/manuscript/AUTHOR_EXTERNAL_METHODS_KNOWN_EFFECTIVE_TRANSFER_SCOPE.md)、[NIRSpec 公开数据资格暂不通过](focused_shear/manuscript/AUTHOR_JWST_NIRSPEC_3399_EFFECTIVE_TRANSFER_ELIGIBILITY_HOLD.md)。外部仪器复现及人工独立证明检查仍待落实。

云电脑临时连接失败后工作区重置；已从此前 v102 的持久资料包核验全部 1,478 项 SHA 和完整恢复 Git bundle，重建干净的当代恢复项目，并重新执行五个已准入算术检查-全部通过。此次恢复不意味着找回历史丢失的原始 Stage358 文件。

## v104：绕开物理截断场尖点的定量恢复

[变高度解析延拓、分量相减与真实慢速计数上界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_SEPARATED_COMPONENT_GEOMETRIC_LIP_HEIGHT_SLOW_ACTUAL_COUNT.md)已通过三份独立数学审查及物理范围审查。物理真实频谱使用 Lipschitz 界估计实数频率节点；解析分支沿几何减小的虚部高度逼近真实截断，再推断清晰孔径和交叉分量并提取固定保护间隔的矩行。原证明下游度数常数错误已修正并重新复核。固定满秩分量行、可比入射质量下，实际 iid 协方差 RMSE 有 (C[(\log N/\log\log N)^{-\beta}+N^{-a}]) 型缓慢上界，其中 N=nm，a、β为固定正数；真实因果无入射事件给出匹配一致性分界 nm→∞。不假设截断场自身在尖点解析，不引入额外光子、分量读数或已知实际曝光数字。

## v105：校准充分条件、受限先验唯一性与开放问题

[实际条件响应校准误差传播](focused_shear/manuscript/SCIENCE_ACTUAL_QUANTITATIVE_UNION_OPERATOR_DISCREPANCY_CALIBRATION_DEBIT.md)及[有效计数充分条件](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CALIBRATION_EFFECTIVE_INFORMATION_DEGREE_SUFFICIENCY.md)复核通过：在同一真实入射谱、目标和注册状态下独立认证误差 ε，固定可比质量时 ε/m→0 且 nm→∞ 足以选度数保持一致性；ε=O(√(m/n)) 为保留名义计数上界量级的充分预算，不是实际校准必要容限。
[局部 TV 解析有效颜色差、不同清晰分支截止端点的精确谱带辨识](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ANALYTIC_EFFECTIVE_BAND_DISTINCT_CLEAR_ENDPOINTS_EXACT_IDENTIFICATION.md)双复审：覆盖实际叠加提取矩阵秩一实例。解析要求作用在每个固定完整谱带内部有效加权条件源差，非任何任意可测源；不要求端点解析。[固定已知 TV 全纯包络的实际 iid 定性一致性](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_COMMON_ANALYTIC_ENVELOPE_QUALITATIVE_IID_CONSISTENCY.md)获三份独立审查，弱-* 紧性不是 TV 范数紧性，未给出显式收敛速率或任意谱带收缩。[两径向项 Mellin 精确唯一性](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_TWO_SLOT_RADIAL_MELLIN_EXACT_UNIQUENESS.md)是受限空间扰动族的结论。
[任意可测颜色形貌、宽分离谱带完整观测律仍开放](focused_shear/manuscript/AUTHOR_DISJOINT_WINDOWS_FULL_LAW_OPEN_RANK_ADJOINT_BOUNDARY.md)：多项式宽盒卷积、单原函数间隔桥接、外支单独零化和短支撑非局部 Mellin 分支均有已审计的构造限制，不能以提取矩阵秩不足推出真实正源同律反例。目前没有一般唯一性，也没有广泛完整同律反例。

## v106：准解析谱形貌、端点重合与非准解析反例限制

[明确的 Denjoy–Carleman 准解析有效源先验](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_QUASIANALYTIC_EFFECTIVE_SOURCE_ISOLATED_ENDPOINTS_EXACT_IDENTIFICATION.md)数学与物理双复审：固定导数权 W_n=n!∏log(j+e) 的类宽于实解析，仍可用真实孤立截止端点识别各谱带的聚合源；严格非解析正源例子用于说明先验扩张，不是同律反例。[固定共同准解析导数包络的实际 iid 定性一致性](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_QUASIANALYTIC_COMMON_ENVELOPE_QUALITATIVE_IID_CONSISTENCY.md)双复审，弱-* 紧性保持真实 TV 各阶导数，未证明速率。
[端点重合的分量图与堆叠秩充分条件](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_QUASIANALYTIC_COINCIDENT_ENDPOINT_COMPONENT_GRAPH_EXACT_RANK.md)双复审：按实际阈值端点精确相等连接分支，而非宽阈值区间相交；固定准解析先验中满列秩足够，但不意味着秩亏即完整记录不可辨识。
[非准解析光滑源同律反例的必要平坦端点条件](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_SMOOTH_ALIAS_NECESSARY_FLAT_CAPS_FOUR_CIRCLE_ENDPOINT_JETS.md)双复审：有方向的实际截断复贡献需平坦，四个端点傅里叶圆上须满足零约束；在限定至多四个径向谱项扰动族时，各谱端点全部导数必须为零。未证明一般 C∞ 唯一性或构造实际正源同律反例。

## v107：特殊端点图退化、非解析实际场和清晰总场同律正源对

[双谱带端点图秩退化的精确分类](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_QA_ENDPOINT_GRAPH_TWO_BAND_RANK_EXCEPTION_CLASSIFICATION.md)双复审：令 c=1/ρ、k=(1+ρ)/(1−ρ)，所提取矩阵秩亏当且仅当谱带是 [a,ca]、[c²a,c³a] 且 k∈{c,c²,c³}。固定有限组几何下，除有限个已知阻塞比外，交叉端点图可给出满秩充分条件。不是完整光学观测律的必要条件。
[真实部分清晰场的非解析 Abel 反演障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_QA_NONANALYTIC_PARTIAL_CLEAR_FIELD_ABEL_METHOD_OBSTRUCTION.md)双复审：固定共同准解析源包络也允许真实部分截断光场非解析，因而不能无条件移植全纯插值速率；不是所有定量方法的不可能性。
[真正的正源跨谱带协方差转移、清晰总场同律反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_POSITIVE_CLEAR_SUM_ONLY_COVARIANCE_TRANSFER_CROSS_DISTINGUISHES.md)双复审：实际外/内清晰分量变化非零而合计严格抵消，两个谱带的协方差不同；但真实交叉重叠场可区分它们，因此并非完整硬环形观测同律反例。一般任意可测颜色形貌的完整辨识仍为开放问题。准解析共同包络的有限实际记录一致性仍仅定性。

## v108：特殊几何与三径向项反例构造的必要限制

[特殊准解析几何的 Green 端点通量绕行障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_QA_EXCEPTION_GREEN_ENDPOINT_MONODROMY_METHOD_OBSTRUCTION.md)双复审：真实中心清晰总场相等时，有限通量构造的原函数绕行迫使各谱带零阶端点系数为零，不能构造对应协方差变化反例，但不是一般准解析唯一性。
[第三径向项的真实 Mellin 零点与固定谱形修复障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_THREE_SLOT_REAL_MELLIN_ZERO_FIXED_PROFILE_CORRECTION_OBSTRUCTION.md)双复审：实际两行矩阵在负实区间有新增必要零点，假设完整同律时 f0 必须与三个谱权正交；连续非零 f0 需至少三次有序符号变化。它排除保留某个具体清晰总场反例的逐点 f0 后仅添加两项系数的修复，不排除同一谱带协方差差距的不同谱形。f0 是带符号的源差系数，不是物理强度。不主张已构造完整硬环形同律对或已证明任意三项唯一性。

## v109：实际接触几何直接恢复与准解析有限记录置信模量

[特殊 k=c 交叉场接触几何的任意紧空间形貌精确恢复](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_K_EQUALS_C_DIRECT_HALF_POWER_CONTACT_SMOOTH_ENDPOINT_ARBITRARY_COMPACT_IDENTIFICATION.md)获三份独立审查通过：只需两接触谱带中任一相应端点的一侧有效源 TV 无穷可微，不需要有限径向展开或谱带内部准解析。有限 k 阶平滑仅约束接触点导数并给出同律条件下的确定性矩界，不主张有限噪声恢复。此前[有限径向项 Mellin 支撑接触定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_K_EQUALS_C_CROSS_MELLIN_TOUCHING_SUPPORT_FINITE_RADIAL_IDENTIFICATION.md)仍是不同假设下的结果。
[三径向项复 Mellin 零点与紧支撑除法限制](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_THREE_SLOT_COMPLEX_MINOR_DIVISIBILITY_LOG_SUPPORT_RESTRICTION.md)双复审：无穷多个复零点给出必要整函数除法，紧支撑商的对数支撑宽度削减 log6；仍未证明真实空档能同时消去，不是完整同律反例或普遍唯一性。
[显式 Bang 条件传播模量](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_QA_BANG_PROPAGATION_CONDITIONAL_CLEAR_FIELD_MODULUS.md)与[准解析共同包络下真实 iid 有限计数网格置信界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_QA_BANG_MODULUS_ACTUAL_IID_GRID_CONFIDENCE.md)均双复审。由同一真实入射总场记录估计固定保护区间的实数节点，使用真实场的 Lipschitz 界覆盖网格，有限拟合后接入准解析阶梯模量；明确保留共享噪声、已知目标质量和固定导数包络。已是实际有限记录的条件置信表达式，不再只是紧性存在性；但尚无简化最终速率或实际所需光子数。不引入额外光学分量测量。

## v110：另外两个退化比例的广源恢复、准解析显式速率与局部端点恢复

[另外两个端点图异常比例 k=c²、c³ 的广源实际恢复](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_K_EQUALS_C2_OR_C3_BROAD_COMPACT_CROSS_ONLY_COLLAR_EXACT_AND_SLOW_IID_UPPER.md)双复审：真实推断出的交叉场存在严格隔离间隔，第一谱带统一部分重叠、第二谱带完全消失。无需准解析颜色形貌；固定保护几何、可比入射质量可直接继承已审查慢速实际 iid 上界。
[固定对数乘积准解析包络的显式双对数统计上界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_LOG_PRODUCT_QA_EXPLICIT_STRETCHED_LOGLOG_ACTUAL_IID_UPPER.md)双复审：由有限 Taylor、小值传播、固定光学路径和真实频率网格误差组合，得保守 RMSE ≤ C exp[-c(loglog(nm))^Λ]+D(nm)^(-b/2)，固定共同包络和几何下常数为正，未评估实际光子数、最优速率或硬件性能。
[k=c 接触几何的清晰场约化截断项及局部可分离端点恢复](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_K_EQUALS_C_CLEAR_CONTACT_LOCAL_SEPARABLE_ENDPOINT_EXACT_RECOVERY.md)双复审：若接触端点处有效非光滑源差仅沿一个固定空间签名（可加平滑余项），清晰场约束和 Abel–Volterra 反演令该端点平滑，随后交叉接触精确识别两组聚合源。任意不光滑频率依赖空间形貌仍开放，无实际计数速率。

## v111：有限空间基端点识别、全纯谱包络更强统计界和局部条件的局限

[固定局部有限空间基的清晰接触恢复](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CLEAR_CONTACT_FINITE_LOCAL_MORPHOLOGY_FOURIER_RANK_EXACT_RECOVERY.md)双复审：端点源差可由有限个固定紧空间签名及有界谱系数组成（另可加平滑余项），若沿固定径向方向的傅里叶评价矩阵具有非恒零解析行列式，则有限阶接触零点可除去，并用 Abel–Volterra 恢复端点平滑性。仅在此已知源先验下精确识别。
[共同 TV 全纯有效差值包络的实际反对数幂统计上界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_COMMON_TV_HOLOMORPHIC_ENVELOPE_ACTUAL_INVERSE_LOG_IID_UPPER.md)双复审。固定共同复谱邻域、TV 界及实际光学保护区间支持四段幂次小值传播，真实 iid 记录给出 C(log(nm)/loglog(nm))^{-γκ} 型保守 RMSE 上界与异常误差项。无需每个绝对个体场本身解析；对偶差值包络更强于准解析先验。无具体光子阈值或未知校准性能。
[所有方向接触导数与局部不光滑截断条件的构造障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ALL_DIRECTION_CONTACT_DIVISOR_AND_LOCAL_CAP_NONSMOOTH_OBSTRUCTION.md)双复审：整个复傅里叶函数的三次因子整除关系与局部移动频率圆不可见截断构造，说明局部条件自身不足以消除所有源变化。然而构造的这对真实正源不可能令完整清晰总场相同，也未满足全部交叉场等式，因而不是完整硬环形观测同律反例。

## v112：名义估计器的真实校准误差、双接触频率约束及主论文基准

[真实条件响应误差传到名义分量节点和准解析/全纯逆模量](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_UPSTREAM_NOMINAL_NODE_CALIBRATION_DEBIT_QA_ANALYTIC_GRID_MODULUS.md)双复审：用独立认证的真实 HIT 概率误差并修正实际噪声方差，拟合同一真实源在名义已知光学下的场，不假设实际失配光学仍满足名义分离。仅为固定已知目标、源先验、认证误差的充分一致性条件，无未知校准性能。
[k=c 的非零约化截断匹配和规则余项/双接触频率约束](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_K_EQUALS_C_NONZERO_REDUCED_CAP_REGULAR_REMAINDER_TWO_RADIUS_COMPATIBILITY.md)双复审：两侧真实截断匹配之外，规则解析余项也必须变为零；同一端点源的不同实际频率圆还须满足交叉场约束。一般完整同律尚未构造。
[主论文正源同律例子选择](focused_shear/manuscript/AUTHOR_MAIN_AIRY_ANNULUS_POSITIVE_EQUAL_LAW_BENCHMARK_SELECTION.md)和[独立幅度与范围复核](focused_shear/manuscript/AUTHOR_MAIN_BENCHMARK_SELECTION_INDEPENDENT_REDTEAM_REVIEW.md)保留真正完整 HIT/MISS 律相同且目标协方差不同的已审查例子。符号非零系数不是已证明的可检测量级；不得把不同瞳孔、目标、源先验混合。[另一个已知非零位移的实际权重对照](focused_shear/manuscript/AUTHOR_MAIN_CLEAR_AIRY_INCIDENT_VS_THROUGHPUT_PREWINDOW_PHYSICAL_CHECKLIST.md)中入射加权目标可识别，吞吐预窗目标不一定可识别；保留 HIT 条件下的分布不同于预窗目标。非圆协方差不自动等于真实引力剪切。

## v113：主论文基准的正源差距证书与同一真实入射采集的严格边界

[已知逆截止效率 Airy 正源同律的显式符号化归一化协方差差距](focused_shear/manuscript/SCIENCE_AIRY_KNOWN_INVERSE_CUTOFF_EFFICIENCY_SYMBOLIC_POSITIVE_NORMALIZED_COVARIANCE_GAP.md)双复审：固定 κ∈[1,2]，η=1/κ、d=0、已知相同瞳孔及真实入射谱，明确的正性保留幅度保证两正源完整普通 HIT/MISS 律相同，同时归一化协方差形状差距有严格正符号下界。没有把符号下界当作实用检测幅度或真实引力剪切。
[任意非负 L¹ 目标的标记截断与统一可积性严格边界](focused_shear/manuscript/SCIENCE_KNOWN_ANNULAR_ALL_L1_TARGET_ACQUISITION_UNIFORM_INTEGRABILITY_BOUNDARY.md)双复审：固定已知硬环形/相位核心模型下，有界目标可以用匹配真实 HIT 标签精确加权；无界固定可积目标用合法截断标签一致恢复。允许目标依赖的已知设计时，目标族统一一致性当且仅当一致可积。否则存在极罕见入射波长负载固定量目标质量，即便记录所有真实入射波长也不够。无任意无界目标的精确一次标记最小数或普遍最优速率。
[已知效率普通 Airy 匹配标签精确分数及固定两源有限风险优势](focused_shear/manuscript/SCIENCE_AIRY_KNOWN_ETA_MATCHED_INCIDENT_TAG_EXACT_SCORE_FINITE_PAIR_RISK_GAP.md)双复审：h=κ−1，真实一次互斥记录分数 Z=2T+O，η(1+h)=1，二阶矩≤2。普通同律两源先验具有精确中点误差下界；同真实入射预算的标记记录已在一个实际 iid 试验后带来严格两点 Bayes 平方风险下降。不是宽源模型所有有限计数的严格 minimax 改善，也未给实际所需剂量。

## v114：真实存活效率、最优直接分数与有限计数下界

[二值标签直接分数的端点最优性](focused_shear/manuscript/SCIENCE_KNOWN_ETA_BOUNDED_TARGET_ENDPOINT_DIRECT_BINARY_SCORE_OPTIMUM.md) 双复审：固定已知有界比值 a=τ/η，取其上下本质端点作两个分数，在精确直接表示类中逐点最小化条件二阶矩；已知 Airy 例子积分上界为 3−2log 2。不是一般光学系统全局最优。
[已知固定存活效率的盲区与一致可积性边界](focused_shear/manuscript/SCIENCE_KNOWN_ETA_BLIND_MASS_SURVIVING_MEASURE_UI_TARGET_ACQUISITION_BOUNDARY.md) 双复审：η=0 区域有目标质量时，即便报告颜色与存活旗标，缺失空间信息仍造成严格同律正源反例；无盲区目标的截断标签一致性及固定目标族统一一致性，当且仅当 τ/η 在有限存活测度 λ=qη 下一致可积。非变化 η_n 的结论。
[实际匹配标签两正源因果计数散度与有限风险下界](focused_shear/manuscript/SCIENCE_AIRY_MATCHED_AFFINE_TAG_POSITIVE_PAIR_CAUSAL_KL_HELLINGER_LOWER.md) 双复审：实际一次 T/O/M 记录、紧有界位姿与正源对给出符号 KL 及独立直接 Hellinger 证书，指定两点最坏 RMSE ≥g_R exp(−nK_pair/2)/2。不等于一般 minimax 速率、实用剂量或真实仪器性能。[经典统计文献对照](focused_shear/manuscript/AUTHOR_PRIMARY_UI_TRUNCATION_RARE_EVENT_COMPARISON.md) 明确区分已有重要性抽样截断/一致可积性与光学新问题。

## v115：有限真实入射计数的定量尾部界与双目标联合解码

[存活测度尾部截断及 p 阶矩条件下的充分上界](focused_shear/manuscript/SCIENCE_KNOWN_ETA_SURVIVING_TAIL_TRUNCATION_ORACLE_P_MOMENT_UPPER.md) 双复审：固定已知 η，实际标签截断偏差、光学近似偏差和真实计数噪声可联合优化。固定 p>1 矩上界时，适当选截断与数学近似次数，得到充分一致恢复速率，不是最优剂量。
[稀有存活区域定量协方差风险下界](focused_shear/manuscript/SCIENCE_FIXED_KNOWN_ETA_ORACLE_RARE_SURVIVAL_TAIL_COVARIANCE_LOWER.md) 双复审：哪怕知道每个真实入射波长和存活旗标，甚至知道每个存活光子的预光学位置，概率 (1−λ(B))^n 的共同无存活 B 事件仍无法区分快速构造的两正源；量化其目标质量造成的误差下界。没有宣称上下界速率已匹配。
[双目标直接联合分数的凸包及协方差偏序边界](focused_shear/manuscript/SCIENCE_TWO_TARGET_DIRECT_VECTOR_SCORE_HULL_LOEWNER_LIMITS.md) 双复审：同一个真实入射的一次互斥标记分数，均值表示等价于凸包条件；二维目标至少三种直接分数。无限取值时可加标签改进随机混合协方差；固定三标签四角反例排除通用最小者，但不排除不可支配设计。已有随机量化原理不是光学新发现，不等价完整光学观测律的最少标签或器件最优。

## v116：一个光谱标记的完整场信息严格强于直接分数表示

[Clear-Airy 已知效率下 reciprocal-affine 线性标签与匹配标签的精确对照](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_AFFINE_RECIPROCAL_TAG_VS_MATCHED_INCIDENT_EXACT_CONTRAST.md) 双复审：η=s=1/κ。非恒定线性 h=α+βs 虽然区分先前普通反例，却仍有另一组正源完整 T/O/M 同律、目标不同；因为完整场行空间 P3 仍无法包含目标比值 1/s。真正匹配 h=κ−1 可恢复入射目标。不可把旧反例的符号差距沿用到新区分任务。
[双目标协方差：单新增标签完整场精确识别 vs 三种 HIT 直接分数](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_TWO_TARGET_ONE_FULL_FIELD_TAG_VS_THREE_DIRECT_SCORES.md) 双复审：同固定真实入射模型，两个目标比值为 s² 和 s³ 的已知正倍数。一种新增标记 h=s/2 便足以依靠完整衍射场同时识别；仅凭固定直接向量分数需要三种 HIT 类别。一对正源使普通完整记录不变而两个目标协方差共同改变。理论信息优势，不等同实际有限剂量、硬件或通用量化最优。
[端点分数实际系数协方差严格下差](focused_shear/manuscript/SCIENCE_KNOWN_ETA_ENDPOINT_VS_PROPORTIONAL_TRUNCATION_PSD_GAP.md) 双复审：同归一化目标、固定紧支持正捕获下界，端点分数严格优于比例截断联合系数协方差；另一个常数基线方案只能保证零均值子空间改善。
[主论文三项冻结结论的文献优先权风险矩阵](focused_shear/manuscript/AUTHOR_FROZEN_CORE_THREE_CLAIM_PRIORITY_RISK_MATRIX.md) 与两个原始文献对照明确已有光谱滤波/色散图像反演技术不是新发现；主贡献必须限定为既定物理瞳孔下目标协方差行空间充要定理及正源严格同律反证。

## v117：单新增标签双目标的实际计数稳定性及硬环瞳接触定理

[双目标单标签真实 iid 一致性与普通误差平台](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_TWO_TARGET_ONE_TAG_ACTUAL_IID_UNIFORM_CONSISTENCY.md) 双复审：同固定已知光学模型、紧支持正源和真实光谱边际，完整单标签记录的目标纤维唯一性给出一致统计恢复。普通观测存在精确同律对，任何真实计数都保留正误差下界，因此充分大但未定量的同一计数下单标签最坏误差严格更低。不是已经计算实际交叉剂量。
[实际共享计数的有限五阶符号喷流上界](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_TWO_TARGET_SHARED_COUNT_SIGNED_ORDER5_RATE.md) 双复审：真实 H 和 T 分数共享同一 n，从真实位姿记录拟合后数学延拓，最高五阶系数及已知质量修正给出充分的联合协方差误差速率；没有额外复数观测，三种直接分数方案有相同已证充分速率阶，但不证明两方案实际风险排序。
[特殊硬环瞳接触三前缀、双尺度有限形态识别](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_K_EQUALS_C_THREE_PREFIX_TWO_SCALE_FINITE_MORPHOLOGY.md) 双复审：实际三截止接触的解析约化及两个尺度完全相同 Abel 核，使有限空间形态在跨双半径秩条件下可严格识别；两径向模式在单半径角度秩不足时仍能跨尺度满秩。任意可测无限形态仍未解决。

## v118：精确有限摘要的复杂度严格下降，及硬环瞳接触秩必要条件

[有限符号 DC 喷流阶数严格最小值 5 / 3 / 2](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_TWO_TARGET_FINITE_JET_ORDER_5_3_2_SHARPNESS.md) 双复审：同固定已知 Clear-Airy 双目标，原 h=s/2 单标签需五阶数学摘要；改为 h=s²/2 时三阶足够且任意一个合法标签的二阶都不够；三种直接 HIT 分数只需二阶。正源反例使低阶摘要在所有方向相同，但目标改变。并非完整场同律或实际有限剂量最优结论。
[单 affine 标签与三直接分数的同位姿记录不可互相随机转换](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_TWO_TARGET_DESIGNS_NO_COMMON_POSE_RECORD_GARBLING.md) 双复审：对全部广泛正源都保持实际标记律的同位姿、逐记录、状态无关随机转换必须保留 MISS 及满足 HIT 概率行空间；两模型行空间不包含彼此。不是一般 Blackwell 不可比或有限风险排序。
[硬环瞳双尺度秩≤2 自动满秩、非零同律差距要求两端点至少秩3](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_TWO_SCALE_AUTOMATIC_RANK2_NECESSARY_RANK3_AT_BOTH_ENDPOINTS.md) 双复审：任意两独立紧空间方向的双尺度 Fourier 秩必足；若真正存在不零差距的完整同律正源，则两处接触端点的非光滑形态秩均须至少三。秩三局部截断兼容和无限秩源类例子均不是完整同律反例。

## v119：实际二次标记改善与严格统计实验比较

[二次标签真实计数三阶充分上界](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_QUADRATIC_TAG_ACTUAL_ORDER3_UPPER_RESERVES.md)、[比例二次标签族同记录稀释](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_QUADRATIC_PROPORTIONAL_TAG_EXACT_THINNING_AND_ENDPOINT_OFFSET.md)、[端点二次标签同场联合系数严格 PSD 优势](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_QUADRATIC_ENDPOINT_ORDER3_ACTUAL_RESERVE_PSD_COROLLARY.md) 均双复审：同一真实入射 n，从 h=s²/2 改为 h=s²，比例族的系数方差包络减半；满区间端点 h_E=(4s²−1)/3 的准确积分包络进一步降至 10/3−16log2/9，且同一线性系数估计方差严格改善。目标依然由单个加权场三阶数学摘要恢复；不是光子剂量减半或最终风险保证。
[仿射与二次单标记的正源两点 KL 顺序反转](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_AFFINE_QUADRATIC_ACTUAL_PAIRWISE_KL_REVERSAL.md) 双复审：存在两组不同物理正源对，具有一致的小非零双目标协方差差距，使两种标签的真实记录散度顺序相反。在任意固定反转倍数下可选择足够小差距，不能声称差距固定且比率无限大。[同固定真实 iid 计数的完整记录不能精确随机转换](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_AFFINE_QUADRATIC_EQUAL_N_IID_NO_EXACT_GARBLING.md) 双复审由 KL 数据处理与张量化推出；即便允许变换记录位姿也成立，非自适应、非近似、非风险排序。
[硬环瞳秩三交叉截断向量 Abel 的 Puiseux 必要结构](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_RANK3_CROSS_CAP_VECTOR_ABEL_PUISEUX_NECESSITY.md) 双复审：第三真实交叉约束虽独立，却具有不同核及平方根型驱动，产生有限局部形态约束而非一般唯一性。抽象局部兼容不等于真实完整同律。
[理论主文信息阶梯表规格](focused_shear/manuscript/AUTHOR_THEORY_ONLY_ALIAS_FINITE_JET_INFORMATION_LADDER_FIGURE_SPEC.md)：普通完整同律反例、精确摘要五/三/二阶，保留真实光学已知模型和适用范围。没有虚构实验量级。

## v120：两种全范围标签、硬环瞳角模态识别与作者复核包

[全范围 affine 与二次标签实际 KL 反序](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_FULL_RANGE_AFFINE_QUADRATIC_KL_REVERSAL.md) 双复审：把两标签都调整到合法全区间，也无法消除两组正源上的相反散度排序；同固定真实 iid 计数精确联合记录转换仍不可能，不是风险全局排序。
[两端点 Puiseux 幅度比例、径向与通量限制](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_TWO_ENDPOINT_PUISEUX_RATIO_RADIAL_FLUX_RANK.md) 与[模式选择性端点正则性定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_MODE_SELECTIVE_ENDPOINT_REGULARITY_COVARIANCE.md) 双复审：实际已知环瞳的各角模式可分别由任一端点的光滑性约束，有限非光滑模式集合限定允许的聚合差异；对特定集合可完全识别目标中心协方差。必须区分质心、无迹部分与迹，不能从径向差异直接推出归一化剪切不变。
[双目标精确数学复现配方](focused_shear/manuscript/AUTHOR_TWO_TARGET_MATH_REPRODUCTION_RECIPE_5_3_2.md)、[伴随论文结论依赖表](focused_shear/manuscript/AUTHOR_COMPANION_TWO_TARGET_CLAIM_DEPENDENCY_LEDGER.md)、[主文及人工审稿核验清单](focused_shear/manuscript/AUTHOR_V119_MAIN_COMPANION_FRAMING_HUMAN_CHECKLIST.md) 已归档；信息阶梯图尚未渲染，严格保持真实入射、理想完整场与精确有限摘要边界。
[公开 POPPY 理想模型适用范围核查](focused_shear/manuscript/AUTHOR_EXTERNAL_POPPY_IDEAL_MODEL_ADMISSION_SCOPE.md) 独立物理范围复审：可前瞻性实现理想圆瞳和无遮拦支撑结构的二值环瞳模拟模型；真实 STPSF 望远镜模板不满足精确定理，仍 HOLD。未下载运行任何代码或数据，不是实测验证。

## v121：两种标签在固定两正源先验上、所有等计数下均严格反向风险排序

[固定两组正源对及共同非零目标差距，所有相同真实 iid 计数 n≥1 的严格最优均方 Bayes 风险反序](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_TWO_FIXED_PAIR_PRIORS_ALL_N_STRICT_BAYES_RISK_REVERSAL.md) 双复审。比之前针对每个 n 重新选择小幅度的结论更强：现在可一次选定两个正源对，光谱标签 h_A=2s−1 与 h_B=(4s²−1)/3 在第一组的协方差估计风险严格优劣方向，与第二组恰好相反，无论同一入射计数是多少。证明使用真实记录 Hellinger 亲和度的乘法和精确平方损失 Bayes 调和夹界，不是 KL 大小自动决定风险。两组固定非零差距并不表示风险差在 n→∞ 时仍有正统一下界，也不等于总体 minimax 或硬件优劣。
[环瞳有限角模式正则性的明确阶乘歧义上界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_MODE_CK_HERMITE_FACTORIAL_AMBIGUITY_BOUND.md) 双复审：真实同律正源对在某模式单侧 TV-C^k 时，接触双侧频率零点至少 k+3 阶；结合紧支持 Fourier 导数和实 Hermite 插值，得到原始无迹协方差形状歧义 ≤16R²(aR)^(2r)/(2r+2)!。质心、迹、中心矩和归一化剪切需各自条件。固定空间尺度下最终阶乘衰减，但初期未必逐阶减小。不是已证明的有限噪声速率或实际源差距。
[旧文献环瞳 OTF 归一化与物理频率坐标](focused_shear/manuscript/AUTHOR_PRIMARY_CLASSICAL_ANNULAR_OTF_NORMALIZATION_SCOPE.md) 已复核；传统前向公式不等于本研究的目标可识别性充要定理。

## v122：从精确同律歧义界到实际统计置信集合，以及严谨方法障碍

[均匀有限 TV Taylor 余项闭包与真实 iid 计数置信纤维渐近上界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_UNIFORM_FINITE_TAYLOR_CLOSURE_ACTUAL_CONFIDENCE_FACTORIAL_CAP.md) 双复审：若固定已知边际与紧支持正源类满足随源对/模式的均匀有限正则性控制，即使弱极限不保留原 C^k 导数，也保留足够的 Taylor 余项。实际有限记录仅拟合原始标记概率，利用紧性在极限使用精确同律阶乘界，不需要把未测的交叉场当作已稳定恢复。置信集合直径的渐近上界与选择估计风险界由此成立；还未证明达到该界的有限计数速度、最优性或误差归零。
[两端点有限正则性与清晰分支前缀方法障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_BOTH_ENDPOINTS_PREFIX_METHOD_BARRIER.md) 双复审：同一混合接触频率给出 max(k1,k2)+3 阶零点，并非阶数相加；先前抽象解析前缀约束不足以额外强迫其他圆周零点。抽象相容构造不是实际光学同源积分律反例。另有真实低阶光谱矩的独立界，但不增加零点。
[伴随论文全计数固定两点先验风险反序的作者位置建议](focused_shear/manuscript/AUTHOR_COMPANION_ALL_N_FIXED_PAIR_RISK_PLACEMENT_UPDATE.md)：优先保留严格且清晰的全 n 结论，区分完整场识别、精确有限摘要和实际风险，不夸大一般风险。

## v123：固定紧模型的渐近 minimax 风险精确刻画

[实际完整 iid 记录、目标观测纤维的最小包围半径定理及 Jung 上界](focused_shear/manuscript/SCIENCE_COMPACT_ACTUAL_IID_ASYMPTOTIC_MINIMAX_CHEBYSHEV_TARGET_FIBER_RADIUS_JUNG_CAP.md) 双复审。对固定紧源类、连续完整条件概率映射 F、连续有限维 Euclidean 目标 Θ，渐近最坏最小均方风险严格等于所有精确同律目标集合的最大最小包围半径平方。下界来自真正同律与 Jensen；上界用全部实际类别的 iid 置信估计和紧性，不把未观测交叉场当作已测量。标量半径为直径一半，二维自旋及三维对称协方差有相应更紧的 Jung 上界。还未求得具体光学纤维的精确直径或有限计数收敛速度；不是自适应采样最优性。
[特殊硬环瞳接触专项证明依赖图与开放问题排序](focused_shear/manuscript/AUTHOR_HARD_ANNULUS_EXCEPTIONAL_CONTACT_PROOF_DAG_RANKED_OPEN_LINKAGE.md)：完整物理模型优先，秩≤2 的确切识别、秩3 局部必要约束、角模态、有限阶数阶乘界与实际置信界分开。目前最关键未解是广泛紧正源真正共享的 clear/cross 积分约束是否决定目标；局部和抽象前缀结构不能证明完整同律或唯一性。

## v124：自适应渐近极限、严格近似转换误差及真正同源积分的小支持约束

[相同完整物理动作域的因果渐近 minimax 半径](focused_shear/manuscript/SCIENCE_COMPACT_FULL_ALLOWED_POSE_CAUSAL_ASYMPTOTIC_MINIMAX_SAME_RADIUS.md) 双复审：固定已知光学标记与全部允许位姿，真实同律纤维在任意共同因果策略下仍同律；若固定全支持 iid 设计也允许，最优因果策略与 iid 的渐近最坏最小均方风险极限相同。没有有限计数相等或换光学系统结论。
[两光谱标签各方向的近似联合记录转换严格正误差下界](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_FULL_RANGE_TWO_DIRECTIONS_POSITIVE_APPROXIMATE_SIMULATION_DEFICIENCY.md) 双复审：同固定两正源先验的 Bayes 风险反序结合有界损失及 TV，证明每个固定相同真实 iid 计数下，无论怎样做状态无关联合随机转换，每个方向的最坏转换误差都有正下界。不是跨计数统一正下界或总体风险排序。
[实际同源清晰场奇谱矩层级及小支持相对歧义消失](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ACTUAL_S_ODD_MOMENT_HIERARCHY_SMALL_SUPPORT_AMBIGUITY.md) 双复审：用真实共同未知源在实际环瞳两清晰分支中的积分约束，将目标原始自旋低阶谱矩联系至高阶空间矩。固定光谱几何、支持半径 R→0 时，原始自旋歧义/R² 一致趋零；不是固定非零半径的一般唯一性、归一化剪切或有限噪声保证。
[两种明示附加源先验的恢复条件](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CONDITIONAL_AFFINE_MOMENTS_AND_KNOWN_TRANSPORT_RESCUES.md) 数学独立复审：共同未知仿射条件质心与中心协方差，或已知跨波段源形态传输卷积，可使特定目标精确恢复。这是额外源先验，不是自动成立的光学规律。[CSST 色差环瞳仿真先例范围](focused_shear/manuscript/AUTHOR_PRIMARY_CSST_CHROMATIC_ANNULAR_SECOND_MOMENT_SCOPE.md) 如实区分已知模板的剪切偏差与任意未知形态目标协方差充要识别。

## v125：小支持完整中心协方差的显式幂次界，以及全状态信息与目标风险的严格区分

[实际同源奇矩层级的小支持显式幂次界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ACTUAL_SMALL_SUPPORT_RAW_SPIN_POWER_CAP.md) 及[完整中心协方差推广](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ACTUAL_SMALL_SUPPORT_FULL_CENTRAL_COVARIANCE_POWER_CAP.md) 均双复审。固定光谱几何与已知环瞳后，真实源支持半径 R→0 时，任意同律正源对的质心差 /R、原始无迹与迹差 /R²、完整中心协方差差 /R² 都有统一正幂次上界。显式控制质心乘积差，不假设原先质心或迹相同；若每个源真实中心协方差迹≥χR²，归一化自旋亦受幂次控制。不是固定非零半径的一般识别、实体测量或有限光子数精度。
[原始自旋真实统计两次极限桥接](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_SMALL_SUPPORT_RAW_SPIN_ITERATED_STATISTICAL_BRIDGE.md) 双复审：每个固定 R 的紧正源类不需要端点光滑性，固定全部动作域的 iid/共同因果渐近 minimax 由纤维半径控制。先令真实计数趋无穷，再令 R→0，则原始自旋相对风险趋零。尚无同时尺度收敛速率，不延伸为完整中心协方差统计保证。
[全状态记录模拟缺陷双向下极限至少 1/2](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_FULL_STATE_DEFICIENCY_LIMINF_HALF_ZERO_TARGET_GAP.md) 双复审：这里使用的正源对目标协方差差距恰为零，某标签却完全无法区分其整体源状态，而另一标签可区分。即便真实计数趋无穷，完整记录转换仍存在不消失下界；这不是目标协方差风险下界，与两种设计都可一致估计目标以及此前正差距两点风险反序均不矛盾。

## v126：固定纯调和矩的严格缩小支持界及更高层的证明限制

[实际同源固定纯调和矩与高径向层的条件推广](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_SMALL_SUPPORT_FIXED_HARMONIC_MOMENTS_RADIAL_LAYER_METHOD_LIMIT.md) 双复审。每个固定纯调和矩在缩小真实支持时都有相对幂次歧义界；若要处理较高含径向迹的矩，必须有逐色低阶同角向矩严格相同等额外条件。否则中心 Taylor 层级含未受控低阶混合项，有限行消除方法不足。不是全部多项式矩恢复、实际正源同律反例、固定半径唯一性或有限剂量结论。
[名义 9/225 原始代码与新证明的复现来源界限](focused_shear/manuscript/AUTHOR_REPRODUCIBILITY_RAW_SPIN_V125_NOMINAL_9_225_PROVENANCE_GUARD.md)：对历史两个源代码已重新核验原始 SHA256，原先复算记录保留；本阶段没有重新执行。精确原始代码、后续恢复重建与新数学证明必须分别标注。

## v127：主论文的严格审稿准备记录

[主论文固定已知 clear-Airy 充要定理物理审稿核对清单](focused_shear/manuscript/AUTHOR_MAIN_CLEAR_AIRY_EXACT_IFF_PHYSICAL_REFEREE_CHECKLIST.md)、[硬环瞳完整 L¹ 权重分类敌意审查与人工复现优先项](focused_shear/manuscript/AUTHOR_MAIN_HARD_ANNULUS_COMPLETE_L1_HOSTILE_HUMAN_REPRODUCTION_REVIEW.md)：代理独立核查没有发现实质性证明缺口，但最应由独立人工从头复现的步骤是 log 接触阈值 U/L=u/l 的零余量 Mellin 逆构造；必须保持实际谱支持、无端点原子、弱边缘处理、最高有限导数阶及精确非零矩条件。实际仪器逐波长已知算子、登记和真实计数前提仍未独立实测验证。
[最终有限范围的截止尖点/解析 germ 文献优先权风险](focused_shear/manuscript/AUTHOR_PRIMARY_FINAL_CUTOFF_CUSP_INTRINSIC_WEIGHTED_MOMENT_SCOPE.md) 及[亚衍射估计的旧文献范围](focused_shear/manuscript/AUTHOR_PRIMARY_SMALL_SUPPORT_TSANG_SUBDIFFRACTION_SCOPE.md) 已归档。不能由有限检索没有找到完全相同结论，就宣称优先权已经认证。
历史恢复状态未变：付费 9/41 原始检查器、表及 proof leaves、轴向光学锚点 936703 字节仍缺失或 HOLD，没有凭数学配方重造历史字节。

## v128：两个独立付费样本流的统计极限与环瞳全局端点表示条件定理

[科学记录和参考记录的紧模型极限](focused_shear/manuscript/SCIENCE_COMPACT_PAID_INDEPENDENT_TWO_STREAMS_JOINT_SCALAR_FIBERS_FIXED_REFERENCE_MINIMAX.md) 双复审：两个真实独立计数都趋无穷时，标量渐近 minimax 由精确联合观测纤维半宽平方决定。如果参考计数 m 固定而科学计数趋无穷，则必须在精确科学律纤维上保留有限 m 次参考实验的最小最大风险，不能把参考律视为已知。简单两态例子联合纤维半宽为零，但仅一次参考实验的极限最小最大平方风险为 3/16。不是具体仪器校准测量、剂量优化或同一个光子的两次记录。
[实际硬环瞳条件性全局端点 Green 表示定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CONDITIONAL_GLOBAL_ENDPOINT_GREEN_REPRESENTATION_GROUP_IDENTIFICATION.md) 双复审：若真实全律零扰动的交叉场及目标聚合同时由同一端点表示给出，且全局系数单值亚纯，则实际交叉原函数非零对数单值性阻碍迫使聚合差异为零。对任意广泛紧Source是否满足此表示还未证明，局部近 DC ODE 不解决移动边缘的全局退化。非广泛固定非零支持的唯一性结论。
[零余量 log 接触 Mellin 构造的物理审稿清单](focused_shear/manuscript/AUTHOR_MAIN_LOG_CONTACT_MELLIN_PHYSICAL_REFEREE_CHECKLIST.md) 与[经典数学参考范围](focused_shear/manuscript/AUTHOR_PRIMARY_MELLIN_COMPACT_SUPPORT_ZERO_SLACK_SCOPE.md) 明确紧分布逆与有界普通谱逆的不同；仍需人工独立验证真实谱支持、无原子、正性保留及非零 log 矩。

## v129：目标固定半径可识别性的精确泛函分析化及真实边缘表示障碍

[实际混合 L¹ 目标行对偶准则与同律纤维精确直径](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_EXACT_GROUP_NUISANCE_QUOTIENT_MIXED_L1_TARGET_DUAL.md) 双复审：在已知真实谱边际的广泛紧条件概率测度（含原子）模型，真实方形捕获核及颜色归一化行的实闭跨度 V 完全决定标量原始目标，同律纤维最大差距严格等于 2dist(F,V)。对允许未知质心且光学核对称的宽先验，完整中心协方差可识别当且仅当五个原始一二阶矩行位于 V。具体固定半径的成员关系尚未解决；不能把含原子类别的对偶构造自动移植至严格光滑正密度类。全局端点表示即使取零聚合 nuisance 商，也不是比宽先验聚合恢复更弱的已解任务。
[真实移动边缘正源同律扰动与高乘子光滑生成元非穷尽](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ACTUAL_MOVING_EDGE_REGULAR_ADJOINT_REPRESENTATION_OBSTRUCTION.md) 双复审：真实弱消去构造给一类完全同律且组聚合差为零的正源；其移动截止边缘处无法由指定高阶光滑生成元表示。它仅排除一种表示策略，不是目标协方差反例，也不排除其他弱或奇异表示。
[双付费样本任意慢发散与有限侧风险值](focused_shear/manuscript/SCIENCE_COMPACT_PAID_TWO_STREAMS_SLOW_DIVERGENCE_UNIFORM_REFERENCE_MINIMAX.md)：独立数学审查通过，两独立计数只需共同趋无穷，无需固定相对增长速度；有界参考计数仍保留有限侧决策实验。不是实际最佳分配或有限计数保证。[理想环瞳上游几何存活率与已入瞳归一化](focused_shear/manuscript/AUTHOR_ANNULAR_GEOMETRIC_SURVIVAL_UPSTREAM_VS_ADMITTED_SCOPE.md) 区分常数存活率不改变精确同律与波长相关存活率改变目标比值；非实测吞吐或真实剂量评价。

## v130：实际闭空间距离的构造性上界与整谱段两尺度源约束

请先阅读更简洁的[资料包导览 READ_FIRST.zh.md](READ_FIRST.zh.md)，不用逐个打开全部阶段文件。

[固定半径真实二次矩目标的混合 L¹ 距离构造上界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ACTUAL_FIXED_R_MIXED_L1_CENTRAL_JET_QUADRATIC_DISTANCE_UPPER.md) 双复审：利用真实中心 OTF 单侧解析系数形成可观测测试行，保留随空间半径耦合的项，颜色常数最优消去，得到任意固定 R 的可构造距离上界。有限近似不等于已证明目标在闭包中，也不能从有限行不能精确表示分段指标就断言不可识别。
[实际全谱段两尺度连续 Volterra 轨迹约束](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ACTUAL_WHOLE_WINDOW_TWO_SCALE_VOLTERRA_TRACE_CONSTRAINTS.md) 双复审：两组光谱的上下移动部分截止形成真实约束，不是人为额外读出。由于积分依赖整个逐色空间傅里叶函数和其频率导数，尚不能视为可直接求逆的单变量 Volterra 方程。固定非零半径的宽先验精确识别问题仍开放。

## v131：光谱近似不足以单独控制径向泄漏，及真实接触谱带二槽限制

[实际中心 Taylor 测试行第一径向降阶图不可闭](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CENTRAL_JET_FIRST_LEAKAGE_WEIGHTED_LOWERING_NONCLOSABLE.md) 双复审：基于实际系数的加权降阶和缩放，可构造在已选谱带趋零的光谱多项式，但其第一径向泄漏趋于非恒定函数。它说明仅控制光谱逼近不足以控制空间耦合；不是全混合范数闭包、非零目标距离或物理同律反例。
[实际接触谱带双径向槽有界零扰动机制的限制](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_TOUCHING_TWO_SLOT_CENTRAL_MELLIN_NULL_OBSTRUCTION.md) 双复审：真实移位分布方程及端点矩阵排除特定共同空间因子的两个有界谱槽，哪怕允许端点跳变。不能外推到全部宽先验来源或全部中心行闭包。
[有限参考流残余目标风险的两点通用下界](focused_shear/manuscript/SCIENCE_GENERIC_FIXED_REFERENCE_PAIR_HARMONIC_TV_AFFINITY_LOWER.md) 数学独立复审：已知精确科学律仍有两个不同参考律的标量目标时，真实有限参考记录的调和重叠给出风险下界，并在对称情况可达到两点最小最大。非实际校准数据或普遍最优剂量。

## v132：完整径向耦合图收敛与有限参考统计理论

[真实中心测试行的全径向多项式图收敛](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CENTRAL_JET_COMPLETE_POLYNOMIAL_GRAPH_CONVERGENCE.md) 双复审：同时控制全部径向系数，得到真实闭观测空间中首项为零但空间耦合非恒定的新方向。仍未证明固定 R 的目标属于闭包，也不是物理等观测反例。

[有限参考流残余风险的最不利先验](focused_shear/manuscript/SCIENCE_GENERIC_FIXED_REFERENCE_LEAST_FAVORABLE_PRIOR_USC.md) 双复审：通用紧空间决策论，有限支撑先验可逼近最坏风险、最不利先验存在、最坏科学纤维可达。任意大支撑的例子是抽象类别模型，不是实际光学验证。

## v133：第一径向系数的稠密性与完整图限制

[遗漏区间构造的第一径向系数投影稠密](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_OMITTED_TILE_FIRST_RADIAL_COEFFICIENT_DENSITY.md) 双复审：在两条真实入射谱带上，第一径向系数投影能够稠密逼近任意函数；每个固定构造确实有完整图极限，但不同构造间高阶项未获统一控制。

[完整 spin 图的两步分布约束](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_COMPLETE_SPIN_GRAPH_TWO_STEP_DISTRIBUTION_RELATION.md) 双复审：完整混合极限满足非平凡两步方程。目标分段指标本身也满足该方程，故不是排除证据。第一系数的稠密性不能自动推广到高阶项或实际协方差可辨识性。

## v134：首两层联合近似受严格约束

[首两层径向系数闭兼容关系](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CENTRAL_SPIN_JOINT_FIRST_SECOND_COEFFICIENT_COMPATIBILITY.md) 双复审：第一系数单独可稠密逼近，两层联合却存在真正的闭限制。限制依赖受控解析条件，目标所需两层为零仍与之相容，不能据此排除目标。

[解析系数提取的通用充分条件](focused_shear/manuscript/SCIENCE_GENERIC_BANACH_HOLOMORPHIC_COEFFICIENT_EXTRACTION.md) 与[实际光学范围说明](focused_shear/manuscript/AUTHOR_CENTRAL_GRAPH_COMMON_COMPLEX_BOUND_SCOPE.md)：只有额外共同复域界才可保证从实区间收敛提取系数；当前未证明任意实际混合图序列满足。另有[固定有限参考流的通用 Hausdorff 连续性](focused_shear/manuscript/SCIENCE_GENERIC_FIXED_REFERENCE_HAUSDORFF_RESIDUAL_MINIMAX_CONTINUITY.md)，不是光学校准或剂量结论。

## v135：真实完整观测空间严格超出中心图

[真实非中心光学行证明完整观测空间严格包含中心图](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ACTUAL_NONCENTRAL_ROW_STRICT_FULL_V_INCLUSION.md) 双复审：实际光学截止处产生的耦合测试行不满足中心图必须满足的方程，甚至扣除颜色和独立空间项也不改变这一结论。这意味着中心近似法不能替代完整光学逆问题；仍未判断目标是否属于真实闭空间。

[首层精确消除的 C¹ 端点障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIRST_LEAKAGE_L1_CANCELLATION_C1_ENDPOINT_BARRIER.md)、[显式 C⁰ 跳跃](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIRST_LEAKAGE_EXPLICIT_COEFFICIENTS_C0_JUMP.md)、[允许共同空间常数的障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIRST_LEAKAGE_COMMON_CONSTANT_C1_OBSTRUCTION.md) 均双复审，限特定数学延拓族，不代表物理谱源不连续或目标不可识别。[KiDS/GAMA 真实多波段形状研究动机](focused_shear/manuscript/AUTHOR_PRIMARY_KIDS_GAMA_BAND_SHAPE_MOTIVATION.md) 不等于实际仪器验证。

## v136：固定非中心频率区间的明确正距离

[消失谱段的无限制权重距离下界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_OFFCENTRAL_INTERVAL_BLIND_TAIL_UNRESTRICTED_DISTANCE.md) 双复审：当频率限制在严格内部区间时，B1 的一部分和 B2 全部不可见，构造显式分离泛函得到严格正的目标距离下界，即使不限制线性权重。低频真实行能够区分它，因此不是完整观测律反例；它比[有限权重证明](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_MOVING_CUSP_FIXED_INTERVAL_BOUNDED_TV_OBSTRUCTION.md)更强。

[假设存在完整等观测源时，局部谱伸缩平滑的固定支撑障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FULL_NULL_DILATION_FIXED_WINDOW_REGULARIZATION_OBSTRUCTION.md) 双复审：共同局部平滑不能同时保持接触两端的真实固定谱窗；这是构造方法的排除，不证明实际等观测源存在。继续研究低频与非中心频率的真实联合约束。

## v137：真实照明子谱段在受限未知支撑下可精确恢复

[统一部分重叠子谱段的严格可辨识性](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_RESTRICTED_UNIFORM_PARTIAL_ILLUMINATED_SUBBAND_MONODROMY.md) 双复审：未知差异仅在受保护子谱段及消失的第二谱带时，通过实际实频率行蕴含的解析延拓、固定对数绕行系数，证明目标原始 spin 可识别。

[饱和与部分重叠两个受保护子谱段的联合可辨识性](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_PROTECTED_SAT_PARTIAL_SUBBAND_TWO_MONODROMIES.md) 双复审：严格分支点分离条件下，两次绕行和清晰孔径奇偶关系分别恢复两组目标。这是正面恢复定理，但要求其他未知色差为零，原始完整双谱带的阈值重叠仍未解决。不等于实际测得复频率或有限光子验证。

## v138：单个稀疏或零面积真源，即使与任意宽先验竞争源比较，也可精确识别

[单个奇异真源对任意宽类正概率竞争源的完整识别](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ONE_SINGULAR_WORLD_AGAINST_BROAD_POSITIVE_COMPETITOR.md) 双复审。固定已知环形孔径、双选谱窗、入射谱权重与真实类别观测律下，若真源的总体空间分布集中在二维面积为零的集合（如未知位置的固定点源或曲线，颜色系数任意），即使竞争源允许是任意正概率紧支撑分布，完整等观测律也迫使其逐色条件空间分布相同。**不是所有弥散源可恢复，不是有限光子定理，也不是实测校准。**

[奇异空间联合差异先验的完整逐色识别](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_SINGULAR_SPATIAL_MARGINAL_FULL_CONDITIONAL_IDENTIFICATION.md) 是前置定理；[真实 Stieltjes 同源约束及正则性](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CLIPPED_STIELTJES_EQUIVALENCE_CLEAR_WEIGHTED_SPATIAL_REGULARITY.md)、[接触对数解析补全](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FULL_NULL_GROUP_CROSS_CONTACT_LOG_RH_COMPLETION.md) 均双复审。[完整谱带共同回路限制](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CONNECTED_BRANCHPOINT_CENTRAL_COMMON_LOOP_LIMITATION.md) 说明中心绕行不能独立识别分组。参见[稀疏多色成像一手先行文献对照](focused_shear/manuscript/AUTHOR_PRIMARY_SPARSE_UNKNOWN_COLOR_DIFFRACTION_SCOPE.md)，不以检索未命中证明新颖性。

## v139：不限特殊环形孔径比值，附确定性稳定性边界

[任意已知硬环形孔径的奇异真源精确识别数学扩展](focused_shear/manuscript/SCIENCE_KNOWN_HARD_ANNULUS_GENERAL_GEOMETRY_SINGULAR_WORLD_EXACT_IDENTIFICATION_MATH.md) 与[真实观测模型范围图](focused_shear/manuscript/AUTHOR_SINGULAR_WORLD_KNOWN_ANNULUS_GENERAL_GEOMETRY_SCOPE_MAP.md)：任意固定已知环形比值、正紧谱带和已校准模型，普通全谱 HIT/MISS 或已知选谱窗类别律均满足前置总体方程；单个零面积真源可完全识别。仍要求完整观测律、已知真实入射谱与校准孔径。

[固定点源数量预算的弱逆连续性](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_SINGULAR_TRUTH_DETERMINISTIC_WEAK_INVERSE_MODULUS.md) 双复审，仅存在模量不提供具体收敛速率。[两个固定点源联合总变差逆不连续](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_TWO_FIXED_ATOMS_TV_INVERSE_DISCONTINUITY.md) 双复审：无谱正则性，即使观测趋同且精确律不同，强范数仍不收敛；分组协方差没有变化。

[混合稀疏/弥散源的部分识别](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_SPARSE_DIFFUSE_SINGULAR_SPECTRAL_MOMENT_PARTIAL_IDENTIFICATION.md) 双复审，在严格等律下共享总体空间分布、零面积集合的谱加权边缘和谱条件均值；加入特定条件才有进一步选谱窗误差界。[真实双星/光晕研究动机](focused_shear/manuscript/AUTHOR_PRIMARY_UNRESOLVED_BINARY_DIFFUSE_HALO_SCIENTIFIC_MOTIVATION.md) 不等于验证本模型。

## v140：普通无遮挡圆孔，不需要谱标签的奇异真源精确识别

[清晰 Airy 圆孔普通全谱 HIT/MISS 的完整条件源唯一性](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_ORDINARY_FULL_BAND_SINGULAR_WORLD_EXACT_IDENTIFICATION.md) 双复审：直接在无遮挡圆孔证明，而非环孔比值趋零。已知且固定的真实入射谱、完整开放二维位置均值律和校准孔径下，一方总体空间光源位于二维零面积支撑即可排除任意不同的宽类正概率紧支撑竞争源。一般弥散真源与有限光子恢复仍不在该定理范围内。

## v141：精确唯一性并不意味着统一稳定性

[固定两个已知点源、有限谱 C^r 正则性下的 TV 病态下界](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_TWO_FIXED_ATOMS_FINITE_CR_TV_LOG_ILL_CONDITIONING.md) 双复审：光谱系数满足共同有限正则包络时仍可能出现指数小的观测差异与多项式级 TV 差异，因此不能保证 Hölder 型逆稳定性。分组空间矩不变，非协方差风险定理。

[特定普通 Airy 圆孔模型的奇异真源弱逆不一致性](focused_shear/manuscript/SCIENCE_CLEAR_AIRY_FIXED_CHART_SINGULAR_TRUTH_NONUNIFORM_WEAK_INVERSE.md) 双复审：有限网格真源各自具有唯一完整律，但随点数增加可逼近早期已证弥散等观测对的一方，使另一方的观测差趋零而真实加权矩间隔仍正。仅该固定模型、点数不受限，没有实际新奇异等观测源或有限光子保证。

## v142：不知道入射光谱，也能精确唯一确定零面积真源的光谱—空间联合分布

[未知谱分布下的普通圆孔或已知硬环形孔径完整联合识别定理](focused_shear/manuscript/SCIENCE_KNOWN_CLEAR_AND_ANNULAR_PUPIL_UNKNOWN_SPECTRUM_SINGULAR_WORLD_JOINT_IDENTIFICATION.md) 双复审并有独立推导。真源无需预先给出总谱分布，可有谱原子或任意连续谱。给定校准孔径、正紧谱范围和单位入射概率，普通 HIT/MISS 完整二维位置观测律下，一方总体空间支撑面积为零即排除任何不同的广义正概率紧支撑候选；整个联合光谱—空间概率与未知谱边缘分布均唯一。不是绝对光通量、未知透过率或未知标定恢复，不保证一般弥散真源或有限光子稳定性。已有单已知点源的未知连续谱恢复有先行研究，本定理的差别在未知空间支撑和整个联合分布。

## v143：已知透过率及有限/无限采样的严格范围

[已知点态颜色效率下的有效联合律与盲谱质量](focused_shear/manuscript/SCIENCE_KNOWN_COLOR_SURVIVAL_UNKNOWN_SPECTRUM_SINGULAR_WORLD_EFFECTIVE_JOINT_BLIND_BOUNDARY.md) 双复审：真实存活光源的联合分布可精确决定，在效率大于零的颜色恢复入射分布；效率为零只能知道总盲入射质量，不知道其联合分布。这不保证极低非零效率下的稳定性，也没有新增存活标签。

[无限 Nyquist 格点与任意有限读数](focused_shear/manuscript/SCIENCE_KNOWN_PUPIL_UNKNOWN_SPECTRUM_INFINITE_NYQUIST_LATTICE_VS_FINITE_MEANS.md) 双复审：整个满足非混叠条件的格点上精确真实均值足以恢复完整场。然而任意有限固定读数，即使仅有一个已知空间点，仍存在不同正平滑谱给出相同读数。不是完整连续律的别名，也不是最优采样间距或统计剂量结论。

## v144：有限联合原子数带来的有限精确采样界

[固定至多 N 个联合光谱—空间原子的通用精确均值采样](focused_shear/manuscript/SCIENCE_KNOWN_PUPIL_UNKNOWN_SPECTRUM_FINITE_JOINT_ATOMS_GENERIC_EXACT_POSE_MEANS.md) 数学独立推导及物理范围通过复核。几乎任意 8N−1 个实际位置的精确 HIT 概率即可区分该类中所有不同联合概率分布。允许原子重合、零权重、未知坐标和颜色。谱区间非退化、空间存在内点时，[连续标量测量至少需要 4N−1 个](focused_shear/manuscript/SCIENCE_FINITE_JOINT_ATOMS_EXACT_SCALAR_MEANS_DIMENSION_LOWER_BOUND.md)。这不是最小数的精确求解。通用解析族 2d+1 原理是 Sontag (2002) 既有结果；本研究提供物理光学完整律唯一性这一应用前提。仅限制空间点数而允许任意连续谱并不满足有限联合原子先验；此前单一已知点源的有限均值不充分定理仍成立。无有限光子、实际器件与噪声保证。

## v145：连续线扫描与任意未知光谱

[单一未知空间点的两条实际线扫描定理](focused_shear/manuscript/SCIENCE_KNOWN_PUPIL_ONE_UNKNOWN_POINT_ARBITRARY_SPECTRUM_TWO_NATIVE_SQUARE_LINE_SCANS.md) 双数学复审：两条与方形像素边平行、互相垂直的真实扫描线任意开区间上的精确均值，足以确定单个共同空间点的位置和任意未知归一化光谱（包括谱原子）。位置已知只需一条线。证明保留有限方形孔径横向 sinc 与偏置，不假设测量积分条纹或傅里叶投影。仍需要连续精确均值，不是有限光子定理。

[两空间点的反例](focused_shear/manuscript/SCIENCE_TWO_NATIVE_SQUARE_AXIAL_LINE_SCANS_TWO_POINT_EXACT_COUNTERPAIR.md)：若两线交叉点在允许源区域内，中心小矩形的两组对角点同权、同谱，在两条扫描线上逐颜色完全相同但真实空间分布不同。这严格限制了单点定理的外推。

## v146：仅一条真实扫描线也可恢复单点未知光谱与偏移距离

[单条扫描线的精确识别定理](focused_shear/manuscript/SCIENCE_KNOWN_PUPIL_ONE_COMMON_POINT_SINGLE_NATIVE_SQUARE_LINE_OFFSET_MAGNITUDE_AND_ARBITRARY_SPECTRUM.md) 经独立复审：固定已知普通圆孔或硬环形孔径，单一共同点且任意未知归一化光谱，两候选源均满足同一先验。一条方形像素边对齐的实际线扫上任意开区间的精确连续均值，决定沿线坐标、垂线距离的绝对值和整个谱概率。只剩镜像反射；若扫描线位于已知源区域外、所有允许点均在同侧，则单线完整唯一。核心为真实带横向方形积分的 Abel 核、解析预解算子以及 DC 奇偶结构与精确 Laplace 比值约束，而非测量额外的谱或无限宽条纹。

[两条不同平行扫描线](focused_shear/manuscript/SCIENCE_KNOWN_PUPIL_ONE_UNKNOWN_POINT_ARBITRARY_SPECTRUM_TWO_PARALLEL_NATIVE_SQUARE_LINE_SCANS.md) 可直接确定带符号的垂向坐标及谱，包含两份独立路线（耦合卷积、真实正 OTF 边缘相对极限）。并非噪声下的实用边缘算法，也不保证多点源、有限采样或实际 Gaia 器件。

## v147：多环振幅/相位孔径下的单点单线定理

[固定已知有限同心复振幅分区孔径的严格推广](focused_shear/manuscript/SCIENCE_FIXED_FINITE_CONCENTRIC_COMPLEX_RADIAL_PUPIL_SINGLE_LINE_DC_ODD_EXTENSION.md) 双复审。只要已知标定孔径在波长缩放下保持同一归一化复振幅形状，有限同心阶梯圆盘的真实自相关在小频率区具有非零奇次系数，因此上述单线定位（除镜像）并恢复任意谱的证明以及两平行线耦合卷积证明都可推广，即使 OTF 在其他频率改变符号。须注意依赖正 OTF 的边缘极限公式未推广；不声称任意连续渐晕孔径或真实相位材料的无色差实现，更没有有限光子稳定性结果。

## v148：任意谱与有限谱原子先验的确定性稳定性分界

[任意未知谱的 W₁ 逆对数下界](focused_shear/manuscript/SCIENCE_KNOWN_POINT_BOUNDED_LINE_ARBITRARY_SPECTRUM_WASSERSTEIN1_INVERSE_LOG_LOWER.md) 双复审：即使空间点已知，固定有界实际线扫描段上，正归一化交错二项式谱对的精确 W₁ 间隔为 (S−L)/N，而原始均值差可按 N 指数变小。不存在统一正 Hölder 逆模量，目前仅为逆对数下界，并非已证最优速率或有限光子结论。

[固定有限联合原子的 W₁ Hölder 逆存在性](focused_shear/manuscript/SCIENCE_FIXED_FINITE_JOINT_ATOMS_EXACT_IDENTIFYING_POSE_WASSERSTEIN1_HOLDER_INVERSE.md) 双复审：任意固定确能识别该模型的解析精确测量菜单，在紧半代数先验下有某个正幂稳定性（常数、指数未计算）。[单个共同空间点、至多 N 个谱原子、已知扫描线同侧](focused_shear/manuscript/SCIENCE_KNOWN_SIDE_ONE_COMMON_POINT_FINITE_SPECTRAL_ATOMS_EXACT_LINE_SAMPLE_BOUNDS_HOLDER.md) 可进一步采用几乎任意 4N+3 个真实线位置的精确标量均值；一般至少 2N+1 个，非最小数精确求解。数学基础已有经典工作；贡献在光学真实捕获律的识别与模型适用条件。

## v149：有限原子也不能无限提高逆稳定指数

[有限 N 个谱原子的 Hölder 指数必要上界](focused_shear/manuscript/SCIENCE_FINITE_SPECTRAL_ATOMS_COMMON_POINT_WASSERSTEIN1_HOLDER_EXPONENT_CEILING.md) 经独立复审：两组各 N 个正原子向同一点谱碰撞，真实 W₁ 差为 h，实际均值差至多按 h^(2N−1) 缩小，因此统一 Hölder 指数不能超过 1/(2N−1)。暂未证明达到该指数。真实有限方形线扫的远场尾界、带限导数与径向 OTF 的 Lipschitz 界已另外核验，为下一步确定性上界提供前提；仍不是实际噪声或光子数结论。

## v150：任意谱的确定性稳定性上界也已证明

[有界真实线段、已知点的 W₁ 双对数上界](focused_shear/manuscript/SCIENCE_KNOWN_POINT_BOUNDED_LINE_ARBITRARY_SPECTRUM_WASSERSTEIN1_INVERSE_LOGLOG_UPPER.md) 通过数学及物理独立复审。固定已知清晰/硬环形孔径、点位置和横向偏移、真实方形捕获与任意归一化光谱。在有界非空开线段的精确连续均值差 δ 足够小时，W₁ ≤ C/loglog(1/δ)。完整链路保留带限延拓、真实远场尾部、像素 sinc 零点与横向加权 Abel 变换，再从真实中心解析展开定量恢复谱矩并进行多项式逼近。此前的 1/log(1/δ) 下界和当前双对数上界**不匹配**，不能宣称最优速率，也不能外推到未知点联合定位、有限样本或有限光子表现。

## v151：任意谱下界加强，并可定量定位沿线坐标

[在倒数谱坐标上构造更难区分的正原子谱对](focused_shear/manuscript/SCIENCE_KNOWN_POINT_RECIPROCAL_CUTOFF_BINOMIAL_SUPERFACTORIAL_W1_LOWER_AND_MOMENT_GAIN_BARRIER.md) 双复审：κ=1/s 下真实有界线段方形捕获核是整个函数，二项式谱对原始均值差可按 (C/N)^N 缩小，而原 s 坐标 W₁ 差仍至少 c/N，故任意谱逆模量下界加强至 c loglog(1/δ)/log(1/δ)。固定谱矩 ∫s dν 的线性有界扫描权重也存在超几何放大壁垒；并未证明任意非线性算法的最优率。当前上界仍为 C/loglog(1/δ)，不匹配。

[未知单点的沿线坐标定量上界](focused_shear/manuscript/SCIENCE_UNKNOWN_COMMON_POINT_BOUNDED_LINE_LONGITUDINAL_LOCALIZATION_LOGLOG_OVER_LOG_UPPER.md) 独立复审：两候选均为单共同空间点，谱和横向偏移均未知；有界线段精确均值差 δ 可控制沿线坐标误差 O(loglog(1/δ)/log(1/δ))。并未得到横向偏移或全联合谱误差的定量界，不是有限光子表现。

## v152：固定已知点、有限谱原子的确定性最优幂指数

[实际有界线扫描、固定已知点的尖锐 W₁ 稳定性定理](focused_shear/manuscript/SCIENCE_FIXED_KNOWN_POINT_FINITE_SPECTRAL_ATOMS_ACTUAL_BOUNDED_LINE_SHARP_W1_HOLDER_EXPONENT.md) 数学及物理双复审。两候选归一化正谱各至多 N 个谱原子，允许相撞及零权重，不要求间距。真实连续均值差 δ 时统一 W₁ ≤ C_N δ^[1/(2N−1)]。此前正二项式碰撞反例证明更大幂指数不可能，因此**在该固定已知点有限谱原子模型中指数已匹配**。证明通过真实方形线扫的分布型 Abel 对数奇性证明谱导数族独立，紧化差商跨越碰撞，再由矩差和多项式插值恢复 W₁。另证明足够密集的某个固定有限位置网格存在，但未给出实际网格大小或常数。不是未知点联合定位、任意谱、实际有限光子或噪声最优率。

## v153：有限位置采样的尖锐稳定性，加上未知点的条件定理

[固定已知点、几乎任意 4N−1 个扫描位置的尖锐指数](focused_shear/manuscript/SCIENCE_FIXED_KNOWN_POINT_FINITE_SPECTRAL_ATOMS_GENERIC_4N_MINUS_1_ACTUAL_LINE_SHARP_W1.md) 双复审：归一化并允许碰撞的谱差商族满足质量零约束，在开稠密且满测度的精确位置元组上存在统一稳定保留量，从而有限精确标量均值也达到 1/(2N−1)；不是最少数或任意固定菜单保证。[已知有限同心复振幅阶梯光瞳推广](focused_shear/manuscript/SCIENCE_FIXED_COMPLEX_CONCENTRIC_PUPIL_FINITE_SPECTRAL_ATOMS_SHARP_W1_EXTENSION.md) 双复审，固定已知点下即使其他频率 OTF 改变符号，证明及尖锐指数仍成立。

[未知共同空间点的条件定理](focused_shear/manuscript/SCIENCE_KNOWN_SIDE_UNKNOWN_COMMON_POINT_FINITE_SPECTRAL_ATOMS_CUTOFF_SINC_GUARD_SHARP_W1_AND_LOCATION.md) 双复审：已知清晰/硬环形孔径和方形捕获，点在已知同侧，且实际外截止处方窗 sinc 非零（如 w<2πL），两候选各至多 N 个谱原子，真实有界线段连续均值差 δ。纵坐标与横向距离平方误差均 ≤Cδ，谱 W₁≤Cδ^[1/(2N−1)]；与扫描线有正距离下限时联合 W₁ 同尖锐指数。若允许触线，对横向距离本身只能保证平方根稳定性，N=1 的尖锐半幂还要求实际允许从触线点向内移动。此定理不包含其他未知形态、任意截止 sinc 零点、复杂多环未知点推广或实际有限光子。经典混合分布强识别理论已有 Heinrich–Kahn 等工作，贡献应准确落在真实光学捕获律的导数族独立性。

## v154：未知点有限精确采样与任意谱完整联合稳定性

[满足截止 sinc 条件的未知共同点：一般 5N+2 个精确线扫描位置](focused_shear/manuscript/SCIENCE_GUARDED_UNKNOWN_COMMON_POINT_FINITE_SPECTRAL_ATOMS_GENERIC_5N_PLUS_2_LINE_SAMPLES_SHARP_W1.md) 双复审。有限谱原子、已知同侧和外截止方窗因子非零时，开稠密满测度的一般位置元组保持 v153 的尖锐谱 W₁ 指数及沿线坐标、横向平方距离 Lipschitz 稳定性；不是最少采样数，不能理解成 5N+2 个光子。

[任意谱、严格外侧距离条件的横向定量上界](focused_shear/manuscript/SCIENCE_UNKNOWN_COMMON_POINT_ARBITRARY_SPECTRUM_OUTSIDE_SQUARE_TRANSVERSE_TRIPLE_LOG_UPPER.md) 及[完整联合 W₁ 的四重对数上界](focused_shear/manuscript/SCIENCE_UNKNOWN_COMMON_POINT_ARBITRARY_SPECTRUM_OUTSIDE_SQUARE_JOINT_W1_FOUR_LOG_UPPER.md) 均双复审。两候选均位于扫描线同一已知侧，距离至少方窗半宽加固定正余量，使用固定有界真实连续均值线段。联合未知位置和任意归一化光谱的误差可定量控制，但上界很保守，非匹配或最优。没有方窗内侧、相切、任意多点、有限光子或仪器表现保证。

## v155：完整联合唯一性推广到多环复振幅阶梯光瞳

[固定已知有限同心复振幅阶梯孔径下的空间奇异真源完整联合唯一性](focused_shear/manuscript/SCIENCE_FIXED_COMPLEX_CONCENTRIC_STEP_PUPIL_UNKNOWN_SPECTRUM_SINGULAR_WORLD_FULL_JOINT_IDENTIFICATION.md) 两份独立数学证明加物理范围核验。未知谱可任意连续或含谱原子；不要求逐颜色的已知通量。只要一方真实总体空间边缘测度的支撑面积为零，在固定标定归一化、多环复振幅形状已知的普通二维方窗成像完整律下，任何广义紧支撑正概率候选若观测相同，则其整个谱—空间联合分布完全相同。异半径圆盘在公共中心区相交面积为常数，实际正负解析奇偶组合识别总空间律，扣除常数后只有对角自相关的解析外部展开；各关键系数不会被复振幅相位相消。此推广不要求 OTF 在非中心处非负，但不等于任意连续渐晕、真实材料相位无色差、弥散真源唯一或有限光子稳定性。

## v156：去除未知点尖锐稳定性定理的外截止 sinc 条件

[通过实际孔径卷积与中心奇偶性消除隐藏冲激](focused_shear/manuscript/SCIENCE_UNKNOWN_COMMON_POINT_FINITE_SPECTRAL_ATOMS_SHARP_W1_CUTOFF_SINC_GUARD_REMOVAL.md) 数学及物理双复审：对于 fixed known clear/annular 标定光瞳，方窗边长任意正值，真实外截止频率恰好落在纵向 sinc 零点也不妨碍之前的有限谱原子、未知共同空间点的尖锐确定性谱指数和位置平方 Lipschitz 结论。严格证明必须先排除 sinc 零点可能隐藏的冲激分布，不能直接除以零。一般 5N+2 个精确扫描位置的结论相应去除这一条件；已知同侧等其余先验保持。仍非最少取样数或有限光子表现。

[连续抛物渐晕孔径的中心偶次项](focused_shear/manuscript/SCIENCE_PARABOLIC_RADIAL_APODIZER_NONZERO_EVEN_DC_COEFFICIENT_PARITY_METHOD_OBSTRUCTION.md) 也已严格得到，说明上述奇偶证明不能直接推广至连续渐晕孔径。**证明工具失效不等于实际成像不可辨识**。

## v157：抛物形连续渐晕孔径的部分完整联合唯一性及一个标量条件补救

[抛物形连续径向振幅孔径的完整联合识别](focused_shear/manuscript/SCIENCE_PARABOLIC_APODIZER_SINGULAR_VARIATION_FULL_JOINT_UNIQUENESS_AND_ROW_OBSTRUCTION.md) 双复审：在真实普通二维成像完整律下，若两候选正概率之差的空间总变差边缘奇异（例如两方空间支撑均为零面积），其未知谱—空间完整联合分布唯一。中心偶部为 1−6y²，得到差分权重的微分关系，而非直接总空间律相等；随后外部解析系数仍可逐步排除所有加权差异。

[一个真实入射谱矩的条件补救](focused_shear/manuscript/SCIENCE_PARABOLIC_APODIZER_UNKNOWN_SPECTRUM_SINGULAR_VARIATION_AND_ONE_SCALAR_RESCUE.md) 双复审：若仅一方真实世界空间边缘奇异，则只需独立知道两候选的任意一个真实入射 s² 或 s⁶ 矩相等，即可排除竞争源的弥散质量并恢复完整联合唯一性。这个标量是额外已知条件，**不是普通成像已自动提供的谱测量**，也未证明它必要。针对较低阶微分/绝对连续条件的正概率反例已证明违反更高阶完整律必要条件，故不是实际等观测混叠。完全未知谱且仅一方真源奇异的强结论仍待解决。

## v158：抛物渐晕孔径在若干真实奇异支撑下不再需要额外谱矩

[一个可数纯空间原子真源或受保护 Helmholtz 节点真源](focused_shear/manuscript/SCIENCE_PARABOLIC_APODIZER_ATOMIC_OR_PROTECTED_HELMHOLTZ_TRUTH_FULL_JOINT_IDENTIFICATION.md) 双复审：空间点数至多可数且位置可未知，普通完整二维成像律足以恢复任意未知联合谱—空间概率，对比候选可为广义正概率；不需要已知额外谱矩。若已知空间域中存在非负 Helmholtz 函数且真实源支持于其零集（如实际已知圆盘的边界圆或已知空间正方形边界），同样可由实际全频方窗律和中心微分关系排除零集外竞争源。这里没有额外傅里叶观测。

[零 Sobolev 容量空间支撑的推广](focused_shear/manuscript/SCIENCE_PARABOLIC_APODIZER_ONE_CAPACITY_ZERO_SPATIAL_TRUTH_FULL_JOINT_IDENTIFICATION.md) 双复审：经典逆最大值原理加实际光学微分关系，证明一个真实正概率源若支持于零 W^{1,2} 容量 Borel 集，则任何同律正概率竞争源均支持于其中，并由已证奇异总变差定理确定其未知联合分布。包含可数点，不等于任意面积为零的集合或维数为零的集合。仍然不是实际有限光子或仪器验证。

## v159：空间支撑拓扑与边界真源的完整恢复

[闭紧零面积支撑的孔洞约束与非分离真源唯一性](focused_shear/manuscript/SCIENCE_PARABOLIC_APODIZER_CLOSED_NULL_NONSEPARATING_TRUTH_AND_HOLE_CONFINEMENT.md) 双复审：固定抛物渐晕孔径，未知谱的唯一真实源支持在闭紧零面积集 N，任何同律正竞争源不得存在于 N 补集的无界连通分支，只能在 N 及有界补集孔洞。若补集连通，没有孔洞，整个未知联合谱—空间分布唯一。这包括具有正容量的非分离直线段等。未证明孔洞一定存在任何实际光学混叠。

[已知规则 Lipschitz 空间域的边界真源](focused_shear/manuscript/SCIENCE_PARABOLIC_APODIZER_KNOWN_DOMAIN_BOUNDARY_TRUTH_HERGLOTZ_JOINT_IDENTIFICATION.md) 双复审：允许空间域为已知闭包，域连通、外部连通，首 Dirichlet 本征函数满足 H^{1,p}、p>2 及连续零边界条件。用全空间同频 Helmholtz 近似在闭包上一致逼近（不必把本征函数延拓出边界），通过真实全部光学频域律及中心微分关系共同排除内部竞争源，进而完整联合唯一。仅此版本不自动涵盖更大的先验域或任意非闭奇异集；没有额外谱矩、有限光子、硬件或优先权结论。

## v160：内部边界真源，即使原先允许更大的竞争空间也唯一

[先由真实成像律缩小支撑，再使用 Helmholtz 正性](focused_shear/manuscript/SCIENCE_PARABOLIC_APODIZER_INTERIOR_BOUNDARY_TRUTH_LARGER_COMPETITOR_JOINT_IDENTIFICATION.md) 双复审。固定已知抛物渐晕孔径，真实源仅支持于一个合格空间域的边界（甚至只占其子集），原先允许的正概率竞争源可以处于更大的紧空间区域。完整同律先由孔洞约束迫使竞争源处于该边界所包围的闭域，再由受保护 Helmholtz 函数或规则域的 Herglotz 近似排除内部弥散质量，恢复未知完整联合谱—空间分布。无需额外提供谱矩或观测边界。条件适用于明确的圆、矩形或符合所列正则性的连通域，不自动覆盖任意多孔零面积集，非有限光子结论。

## v161：有限分离边界的联合唯一性与高阶渐晕孔径的严格前向结构

[抛物渐晕孔径、有限分离规则边界](focused_shear/manuscript/SCIENCE_PARABOLIC_APODIZER_SEPARATED_REGULAR_BOUNDARY_COMPONENTS_FULL_JOINT_UNIQUENESS.md) 双复审：真实空间支撑位于有限个成对正距离分离的规则域边界，填孔后并集的外部连通。真实普通同律先限缩竞争世界填孔域，再对各孔用固定频率局部 Dirichlet 正函数、全局 Helmholtz 一致逼近和两条实际光学关系排除内部弥散质量，最终完整未知联合律唯一。尚未覆盖相接/共边的孔洞或任意拓扑。

[整数次多项式径向振幅孔径 A_m=(1−r²)_+^m 的前向定理](focused_shear/manuscript/SCIENCE_INTEGER_POLYNOMIAL_RADIAL_APODIZER_NATIVE_EVEN_POLYNOMIAL_AND_EDGE_FORWARD.md) 双复审：真实归一化光学传递中心偶部的精确有限多项式、首个非零奇次项和物理外截止边缘的幂次。m=2 时 Q₂=1−20y²/3+80y⁴/3≥7/12；可推出受保护非负 Helmholtz 节点的支撑共享条件，但本阶段**尚未证明 m=2 或一般整数 m 的完整联合唯一性**，不会把前向公式误作逆问题定理。

## v162：二阶多项式渐晕孔径的完整联合唯一性

[固定 A(r)=(1−r²)_+² 的完整联合恢复](focused_shear/manuscript/SCIENCE_M2_POLYNOMIAL_APODIZER_SINGULAR_VARIATION_AND_FINITE_ATOMIC_TRUTH_FULL_JOINT_UNIQUENESS.md) 数学与物理双复审。对已知标定归一化孔径的普通完整二维均值律，若两候选差的空间总变差边缘奇异，则未知全联合谱—空间概率唯一。进一步，若一方真实源仅支持于未知有限个空间点，可以通过在这些点具有三重零点的全纯多项式平方进行实际中心微分关系检验（非新增观察），强制广义正概率竞争源支持在相同有限点集，从而恢复完整未知谱及空间。受保护非负 Helmholtz 节点也可通过严格正的偶部 Q₂ 共享支撑。没有一般 countably infinite 或任意面积零真源的 m=2 定理。

[平面全紧集 Helmholtz 一致逼近数学工具](focused_shear/manuscript/SCIENCE_PLANAR_FULL_COMPACT_HELMHOLTZ_APPROXIMATION_SAAK_REDUCTION.md) 已通过独立数学复审；使用经典调和 Mergelyan 及紧支撑势函数对偶。其触碰孔洞的实际光学应用需要单独严格证明，不能把内部共享接缝视为独立局部 Helmholtz 区域。

## v163：所有固定整数次多项式渐晕孔径，以及无内部接缝的规则孔洞

[一般整数 m≥1 振幅 A_m=(1−r²)_+^m 的联合唯一性](focused_shear/manuscript/SCIENCE_INTEGER_M_POLYNOMIAL_APODIZER_SINGULAR_VARIATION_AND_FINITE_ATOMIC_TRUTH_FULL_JOINT_UNIQUENESS.md) 已通过独立数学及物理复审。任意未知联合谱—空间概率，若差的空间总变差边缘奇异，真实普通完整成像律确定其全联合分布。进一步，一方真实空间位置仅为任意未知有限点集（每点可有任意谱），则对任何广义紧支撑正概率竞争源也成立；通过真实中心微分关系的正全纯多项式平方测试共享有限支持，再由外部 Stieltjes 系数非零进行联合消去。这涵盖固定任意整数 m，不能外推为任意连续光瞳或 m≥2 任意可数/非原子奇异真源。

[抛物渐晕孔径的无内部接缝规则孔洞](focused_shear/manuscript/SCIENCE_PARABOLIC_APODIZER_NO_INTERIOR_SEAMS_REGULAR_HOLES_FULL_JOINT_UNIQUENESS.md) 双复审：闭零面积集填孔后，内部恰为各有界补集分支且没有共享内部接缝，各孔具连续零边界正本征函数时，可在填孔紧集上逐孔构建同频的统一逼近，用真实两条光学关系排除弥散竞争质量。包括外切圆盘和满足条件的可数孔洞，不要求孔间正距离；共享内部墙/狭缝与任意不规则域仍不覆盖。没有额外实测波形或有限光子定理。

## v164：广义真源的原始调和矩与实际奇部谱矩补救

[所有整数次多项式径向光瞳的原始调和矩识别](focused_shear/manuscript/SCIENCE_INTEGER_POLYNOMIAL_PUPIL_RAW_HARMONIC_MOMENTS_FIRST_ODD_WEIGHT_AND_EVEN_ROW_OBSTRUCTION.md) 双复审：未知任意联合谱—空间分布，真实完整方形观测律可得到所有无权调和原始矩、原始一阶矩和无迹原始二阶矩；第一非零奇项还确定带权 s^(2m+1) 的调和原始矩，包括真实入射谱矩 E[s^(2m+1)]。这不要求直接积分可能发散的图像强度矩。非调和原始矩的反例只保持**整个偶部**，明确不是完整律混叠，更不是物理剪切或中心化协方差统计量不可辨识证明。

[全整数阶的单标量补救和受保护节点真源](focused_shear/manuscript/SCIENCE_INTEGER_M_POLYNOMIAL_APODIZER_ONE_SINGULAR_TRUTH_SCALAR_RESCUE_AND_PROTECTED_NODAL.md) 双复审：一方奇异空间真源若独立知道两候选的 s^(2m) 或 s^(4m+2) 任一真实入射矩相等，即可排除广义竞争源的支撑外质量；受保护非负 Helmholtz 节点结构也能补救。不是普通数据已自动提供的额外谱矩。

[单色或已知谱段端点真源的自动谱矩补救](focused_shear/manuscript/SCIENCE_INTEGER_M_POLYNOMIAL_APODIZER_ACTUAL_ODD_SCALAR_EXTREMAL_SPECTRUM_SINGULAR_TRUTH_UNIQUENESS.md) 双复审：实际首个奇部已确定 E[s^(2m+1)]，从而单色（波长未知）或只在已知谱段两端点有光谱质量的奇异真源，借 Jensen 或凸弦极值排除竞争源弥散质量，无需额外供给谱矩。任意内部双色或任意未知谱的普遍单奇异真源结论仍未建立。
## v165：未知径向光学系统的调和矩不变量，以及完整实际成像律的严格反例

[任意归一化径向光学系统](focused_shear/manuscript/SCIENCE_FIXED_NORMALIZED_RADIAL_COMPACT_OTF_RAW_HARMONIC_MOMENT_INVARIANCE.md) 与 [不同未知色变径向 PSF](focused_shear/manuscript/SCIENCE_UNKNOWN_DIFFERENT_CHROMATIC_RADIAL_PSFS_RAW_HARMONIC_INVARIANCE.md) 均已通过独立数学和物理复审：即使两候选的逐色径向 PSF、光谱和带宽均未知且不同，逐色关于同一配准原点径向、单位真实增益、各自有限公共带宽等条件下，真实完整的二维开位姿方形均值律仍确定全部无权原始调和矩。无需假定图像的普通空间矩有限，也无需直接测量复傅里叶数据。不能外推为未知增益、偏移、非径向光瞳或有限光子稳定性。

[固定抛物渐晕光瞳的完整律充要刻画](focused_shear/manuscript/SCIENCE_PARABOLIC_PUPIL_FULL_LAW_RAW_HARMONIC_POLYNOMIAL_IFF.md) 双复审：已知 A(r)=(1−r²)_+、任意未知联合谱—空间正概率、谱段及空间支撑均有内部时，全部实际普通 HIT/MISS 律恰能确定无权原始调和多项式矩。由实际截断光学传递函数精确二阶微分关系构造紧支撑正归一化源对，每一个指定非调和多项式原始矩都可不同（包括原始二阶迹），但任意位姿成像概率完全相同。这一结果严格强于 v164 仅偶部相同的反例；不代表已知共同谱边缘、奇异真源、任意光瞳、中心化协方差、物理剪切或统计推断。一般整数阶推广仍待复审。
## v166：全部整数多项式光瞳的完整原始联合多项式信息分类

**[核心定理与证据索引](THEOREM_INDEX.md)**：从单一入口浏览主定理、奇异真源全联合恢复、确定性采样误差及历史来源，不需要逐个看超过两千份阶段文件。

[核心完整分类](focused_shear/manuscript/SCIENCE_INTEGER_POLYNOMIAL_APODIZER_FULL_LAW_JOINT_RAW_POLYNOMIAL_CLASSIFIER.md) 双复审通过。任意固定整数 m≥1、已知校准 A_m(r)=(1−r²)_+^m、真实单位增益、零色移、已知方形注册、谱与空间内部支撑，任意未知正联合概率。一个有限原始联合多项式 p(s,x) 能否被完整实际成像律确定，充要条件是满足光瞳决定的精确微分方程 (L0+CΔ_x)p=0，等价于真实中心偶/奇 Taylor 行有限线性张成。对任意不属于此空间的多项式，用实际截断光学传递函数的精确伴随算子构造正归一化反例，两源所有真实位姿 HIT/MISS 一致，但该原始矩不同。纯谱多项式只有 1 和 s^(2m+1) 的线性组合，纯空间原始多项式恰为调和多项式。这是多项式测试的完整充要分类，不适用于任意非多项式、未知光瞳、已知共同谱边缘、中心化协方差、物理剪切或有限光子结论。

[全阶精确 OTF 二阶方程及真实截止](focused_shear/manuscript/SCIENCE_INTEGER_POLYNOMIAL_APODIZER_ACTUAL_CLIPPED_ODE_FULL_LAW_RAW_HARMONIC_IFF.md) 与 [完整中心角向行](focused_shear/manuscript/SCIENCE_INTEGER_POLYNOMIAL_APODIZER_COMPLETE_CENTRAL_ANGULAR_ROWS_FINITE_JET_CLASSIFIER.md) 双复审；[独立经典 Bessel/超几何前向推导](focused_shear/manuscript/SCIENCE_PRIMARY_DLMF_POLYNOMIAL_APODIZER_EXACT_FORWARD_ODE.md)。不把经典前向方程当成新逆问题优先权的证据。新推导和复审记录不是恢复的历史原字节。
## v167：已知谱信息如何改变全部原始多项式目标的信息空间

[已知连续正谱边缘 q](focused_shear/manuscript/SCIENCE_INTEGER_POLYNOMIAL_APODIZER_KNOWN_Q_FULL_LAW_JOINT_RAW_POLYNOMIAL_CLASSIFIER.md) 双复审：保持两源的真实谱边缘逐色完全相同，仍可构造完整成像律等价正源。联合原始多项式可辨识充要为 A p 与空间 x 无关，即 v166 微分方程核加上任意纯谱多项式（其积分独立已知）。纯空间原始多项式恰为调和多项式加原始二阶迹的倍数。固定已知 q 不同于共同但未知 q；连续正谱不同于离散谱。[经典 Semboloni 已知有效入射谱与有限 PSF 矩修正的范围](focused_shear/manuscript/SCIENCE_PRIMARY_SEMBOLONI_KNOWN_EFFECTIVE_MARGINAL_FINITE_PSF_MOMENT_SCOPE_ADDENDUM.md) 明确原始迹修正已有先例，不据此主张新颖性。

[有限个独立已知的真实入射谱多项式矩](focused_shear/manuscript/SCIENCE_INTEGER_POLYNOMIAL_APODIZER_FINITE_KNOWN_SPECTRAL_MOMENTS_RAW_JOINT_CLASSIFIER.md) 双复审：给定谱矩向量在可行矩凸集相对内部时，联合原始多项式充要条件推广为 A p∈span{L0 r_j(s)}，等价于原方程核与已知谱多项式张成之和。确切相容的光谱及正保留空间存在；反例严格保留每个给定谱矩。若给定谱矩在凸集边界则另需定理。纯空间调和矩不需要额外谱矩，而添加原始二阶迹的条件等价于 s² 在 1,s^(2m+1) 与已知谱多项式的张成空间中。不是中心化协方差或有限光子推断。

[受控解析非多项式目标](focused_shear/manuscript/SCIENCE_INTEGER_POLYNOMIAL_APODIZER_CONTROLLED_ANALYTIC_RAW_JOINT_TESTS.md) 双复审：A p=0 的必要性用实际光学伴随零方向；在明确的种子解析延拓和级数严格收敛条件下，一致逼近可识别的多项式核证明充分性，并给出小空间频率下严格为正的非多项式原始目标示例。不意味着任意解析偏微分方程解或任意非多项式目标均可识别。
## v168：有限个谱矩的边界可使联合谱—空间完整恢复

[谱矩凸集边界及未知有限颜色逐层截止恢复](focused_shear/manuscript/SCIENCE_FINITE_SPECTRAL_MOMENT_BOUNDARY_AND_FINITE_UNKNOWN_COLORS_FULL_JOINT_CUTOFF_PEELING.md) 双复审。一个可行谱矩向量在相对边界，等价于存在一个非恒零非负谱多项式（属于给定矩及常数张成）其期望为零；因而所有正概率候选的谱均限于同一个有限零点集合。相对内部则可容纳具有严格正连续密度的谱，v167 完整原始多项式分类适用。

更一般地，两候选谱边缘各自有限支持（颜色和权重均可未知、可不同），已知校准固定径向紧带宽光学传递函数在实际外截止内任意靠边有非零值。通过真实外截止环带逐层隔离剩余最高截止颜色，利用紧支撑空间有限测度的傅里叶解析唯一性逐个恢复其空间分布和权重。这是完整联合谱—空间律的唯一性，不只有限原始矩。没有增加实测频率或光谱标签；必须两候选均有限谱，不代表只有一方有限而广义竞争方可无限谱，也非有限噪声定理。
## v169：只有真实源单色也可能不能完整恢复

[两色有限真谱与连续竞争谱的完整实际律反例](focused_shear/manuscript/SCIENCE_INTEGER_POLYNOMIAL_APODIZER_TWO_COLOR_TRUTH_CONTINUOUS_SPECTRUM_FULL_LAW_ALIAS.md)、[单色弥散真源与连续竞争谱反例](focused_shear/manuscript/SCIENCE_INTEGER_POLYNOMIAL_APODIZER_MONOCHROME_TRUTH_CONTINUOUS_SPECTRUM_FULL_LAW_ALIAS.md) 均双复审通过。对任意固定已知整数 m≥1 多项式径向光瞳及谱段内部指定 s*，足够宽而有限的空间圆盘内，可构造真实单色正概率和连续谱正概率；两者全部实际普通方形 HIT/MISS 位姿概率完全相同。用真实截断光学传递函数的伴随关系处理谱变量分段二次函数的有限导数跳跃，保证正归一化和真实截止处积分分部合法。两个世界有相同实际可辨识的首奇谱矩而不同的更低次纯谱矩。两色版本的真实谱只有两个相等权重的谱原子。

这不否定双方都有限谱的 v168 完整恢复，也不否定奇异空间真源及谱段端点的单色唯一性；反例是真正弥散空间源、明确大支撑条件，不表示每个单色真源都混叠。更锋利的空间半径阈值正在双复审。没有新光学仿真、有限光子或中心化协方差推断。
## v170：单色真实源的锐利空间半径阈值（双数学复审及物理复审通过）

[核心锐利阈值定理](focused_shear/manuscript/SCIENCE_INTEGER_POLYNOMIAL_APODIZER_SHARP_MONOCHROME_DISK_RADIUS_THRESHOLD.md)。固定已知校准、归一化的整数多项式径向光瞳 m≥1，已知谱段内部单色真源 s*（竞争源可以是任意正概率的连续谱或混合谱），准入空间为已知圆盘半径 R。设 j_{0,1}≈2.4048 是 J0 的第一正零点。

**R≤j_{0,1}s*：每一个单色真源均能由真实完整的普通成像律唯一确定全联合分布，包含临界等号。R>j_{0,1}s*：每个这样的半径都存在一个弥散单色正概率真源与连续谱正概率竞争源，全部实际 HIT/MISS 观测律完全相同。** 大半径是反例存在，不表示每个真源都不唯一。

证明通过真实截止处全角平均 J0 的正性及临界等号时紧接截止上方的负性排除低 s 竞争质量；再用已知首奇入射谱矩迫使同一单色。反面以第一 Dirichlet 圆盘模的非负平滑及真实伴随构造严格正概率同律对。这是校准模型的精确可辨识性相变，不是有限光子分辨率、真实设备性能或任意未知光瞳定理。[经典 Bessel/Helmholtz 非消失球阈值与 Green 恒等式](focused_shear/manuscript/SCIENCE_PRIMARY_SALO_SHAHGHOLIAN_BESSEL_ZERO_SUPPORT_THRESHOLD_SCOPE.md) 作明确先例归属，未宣称论文优先权。透明硬圆孔 m=0 的不同截止正则性需另证。
## v171：普通透明圆孔同样存在精确锐利阈值

[透明圆孔直接证明与空间边缘完全相同的反例](focused_shear/manuscript/SCIENCE_CLEAR_PUPIL_SHARP_MONOCHROME_DISK_THRESHOLD_SAME_SPATIAL_MARGINAL.md) 双复审。普通透明圆孔（m=0，Airy）真正截断传递函数是 C¹ 且弱二阶导局部可积，而非 m≥1 的 C²；以真实 W²,¹ 截止处积分分部单独证明。结论与 v170 一致：内部单色真源 s* 的已知准入圆盘 R≤j0 s* 时，所有真源相对广义正竞争概率唯一；严格更大半径时，每个 R 存在真实单色弥散正源与连续谱正竞争源全部实际观测律相同。

更强的是透明圆孔反例的**整个无权积分空间边缘分布也完全相同**，但光谱及联合谱–空间分布不同，真实 J0 角向截止测试和首奇谱矩 E[s] 给出唯一性侧。并非空间边缘不可辨识，很大半径也并非所有单色真源都混叠。未推断有限光子分辨率、光学装置性能或中心化协方差的统计不稳定。
## v172：硬环光瞳唯一性侧推广；普通透明圆孔完整原始联合多项式分类

[正径向 OTF 与严格单调入射谱标量的单色唯一性](focused_shear/manuscript/SCIENCE_POSITIVE_RADIAL_OTF_MONOTONE_SCALAR_MONOCHROME_DISK_UNIQUENESS.md) 双复审。已知校准的径向紧支持传递函数严格正于物理截止 κ* 内，且完整律识别（或独立提供）严格单调入射谱标量时，单色真源在 R≤j0 s*/κ* 的圆盘内对广义正概率竞争者完全唯一，包括等号。透明圆孔、固定硬环孔、有限非负同心阶跃光瞳均满足正重叠与首奇 E[s] 条件。此推广没有给出硬环或一般阶跃光瞳超阈值反例（透明圆孔已有 v171 完整尖锐性）。不能从 PSF 非负性自动推广到可能变号的 OTF。

[透明圆孔完整原始联合多项式测试](focused_shear/manuscript/SCIENCE_CLEAR_PUPIL_FULL_LAW_RAW_JOINT_POLYNOMIAL_CLASSIFIER_UNKNOWN_AND_KNOWN_Q.md) 双复审：未知任意正联合谱空间概率下，完整真实律确定原始联合多项式 p 充要条件为 A p=0，A=∂_s²+(s²∂_s²−s∂_s)Δ_x，采用真实截断 C¹/W²,¹ 伴随积分分部。纯空间原始多项式全部可辨识（整个积分空间边缘可恢复）；纯谱多项式仅 1,s。已知真实谱边缘且局部内区有正密度下界时，充要为 A p 与空间坐标无关，反例逐色严格保留给定谱边缘。该已知谱必要性不能套用到离散/薄边缘。不等同于任意非多项式、有限光子或物理剪切统计量。前向圆孔公式及经典微分矩关系有明确 [原始文献范围](focused_shear/manuscript/SCIENCE_PRIMARY_CLEAR_DISK_WEAK_EDGE_ODE_BATENKOV_SCOPE.md)，不宣称优先权。
## v173：真实硬环光瞳谱矩混叠；透明圆孔的谱矩侧信息与非多项式目标

[硬环与有限径向阶跃实际 OTF 的弱 D-finite 消去与原始谱矩反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_STEP_ACTUAL_WEAK_DFINITE_ANNIHILATOR_RAW_SPECTRAL_ALIAS.md) 双复审。利用实际等/不等圆盘重叠的弦长导数和有理 Euler 微分结构，构造共同微分消去算子；真实物理内部转折和外截止处的有限阶分布残差由左乘正确零阶数多项式消除。紧支撑伴随零方向构成正单位质量源对，全部实际位姿律完全相同，积分空间边缘也相同。每个固定 0<ρ<1 的硬环光瞳都有真实入射 E[s²] 不同的这种反例；一般有限径向阶跃至少有一项纯谱多项式矩混叠。未判定 E[s³] 的完整类别，未涉及给定共同 q 或中心化协方差的统计桥梁。[经典圆交叠、共同左倍数及分布节点消去先例](focused_shear/manuscript/SCIENCE_PRIMARY_UNEQUAL_DISK_CHORD_LCLM_FINITE_KNOT_SCOPE.md)。

[透明圆孔有限给定谱矩原始多项式分类](focused_shear/manuscript/SCIENCE_CLEAR_PUPIL_FINITE_GIVEN_SPECTRAL_MOMENTS_RAW_JOINT_CLASSIFIER.md) 双复审：独立给定有限谱多项式 r_j 真入射矩，值位于可行矩凸集相对内部，充要为 A p∈span{r_j″}，真实 W²,¹ 截止伴随支持保持全部给定谱矩。积分空间边缘本已可确定。

[透明圆孔受控解析、分离空间傅里叶模式及精确一致闭包](focused_shear/manuscript/SCIENCE_CLEAR_PUPIL_CONTROLLED_ANALYTIC_AND_SEPARATED_FOURIER_RAW_TESTS_CLOSURE.md) 双复审：满足明确收敛条件的解析奇部种子及满足标量微分方程的全局分离模式可辨识；完全截止外的模式是实际中心原生解析续接推断的函数，绝非物理截止外信号或额外测量。可积全局模式叠加充分，任意连续测试的真实光学行一致闭包充要，局部一般 PDE 解充分性未证明。没有有限计数结论。

[锐利单色阈值的人工数学复现核对表](focused_shear/manuscript/AUTHOR_SHARP_MONOCHROME_J0_PROOF_REPRODUCTION_CHECKLIST.md) 由两份原作者证明、五份独立复审静态阅读整理，强调临界等号、真实谱标量、弱截止和正质量，不是实际人工验收或新仿真。
## v174：硬环光瞳纯谱多项式目标的完整锐利阈值

[纯入射谱多项式完整充要分类](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_PURE_SPECTRAL_POLYNOMIAL_EXACT_CLASSIFIER_SEPARATION_THRESHOLD.md) 双复审通过。固定已知校准的硬环光瞳遮挡比 0<ρ<1，谱变量 s∈[L,S] 已知范围，未知任意紧支撑正联合谱–空间概率，完整普通方形实际成像律：

- **ρS<L 严格分离：纯谱多项式恰可确定 1,s,s³ 的线性组合。**
- **ρS≥L 相切或重叠：恰可确定 1,s 的线性组合。**

[严格分离三阶谱矩证明](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_STRICT_SEPARATOR_INCIDENT_CUBIC_SCALAR_OBSERVABILITY.md)：真实原生两支清孔径解析延拓取算术平均恢复实际截断和，用真实截止间隙隔离外圈贡献，中心三阶差分精确得到 E[s³]，无需已知谱边缘、空间协方差或更高次空间矩。相切/重叠的必要性是**实际全律正归一化反例**，不是因为提取方法失效而断言不可辨识：去除旧的接触 Green 通量公式中空间自旋预因子，得到谱边缘不同、总入射质量相同的实际零方向；严格重叠时在谱段内嵌接触子谱段。弱 D-finite 消去排除其他纯谱多项式。

该结果不是已知 q 的协方差目标定理，不是任意非多项式谱函数，也不涉及混合空间–谱目标、有限光子统计或仪器性能。[校准与适用范围](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_DFINITE_SPECTRAL_CALIBRATION_AND_CUBIC_SCOPE_MAP.md)、[人工核对表](focused_shear/manuscript/AUTHOR_HARD_ANNULUS_PURE_SPECTRAL_POLYNOMIAL_PROOF_CHECKLIST.md)、[原始文献范围](focused_shear/manuscript/SCIENCE_PRIMARY_UNKNOWN_JOINT_HARD_ANNULUS_SPECTRAL_POLYNOMIAL_THRESHOLD_SCOPE.md)。
## v175：普通透明圆孔完整成像律零空间的紧支撑 L² Green 分解

[实际完整成像律零方向的紧支撑 L² 伴随分解](focused_shear/manuscript/SCIENCE_CLEAR_PUPIL_ACTUAL_FULL_NULL_COMPACT_L2_GREEN_FACTORIZATION_NEIGHBORHOOD_C2_CLASSIFIER.md) 已通过严格独立数学与物理复审。已知标定透明圆孔 m=0、真单位增益、已知正谱段与空间准入圆盘 J，任意两个正联合源的实际完整成像律相同，则有限有符号差测度可显式写为 D=A*B，其中 B 是严格支持在 J 内的 L² 联合密度（非正性要求），A=∂_s²+(s²∂_s²−s∂_s)Δ_x。允许真实谱端点和空间原子。

证明利用实际实频圆积分经复二次曲面恒等性，真正原生解析奇部与实际截止消失消除 Green 商的分支切线，阈值可去及严格 Paley–Wiener 空间支撑、实频衰减得到联合 L²，再由通量分布导数得到真实零方向，包括端点原子。复频和原生截止外分支不是额外物理测量。[经典数学工具范围](focused_shear/manuscript/SCIENCE_PRIMARY_HORMANDER_PALEY_WIENER_VESALAINEN_QUADRIC_SCOPE.md)：Hörmander 紧支撑 Fourier 定理与 Vesalainen 非零复二次曲面解析除法并不直接给出新 Green 分解。

因此实值 C² 测试函数若在**整个闭准入积 J 的开邻域**满足弱偏微分方程 A p=0，则原始积分必可辨识；若方程在准入内部不成立则有真实正同律反例。通过先空间再谱向平滑及 B 的紧支撑配对，不依赖全局傅里叶模式和多项式逼近。尚未证明只在内部定义弱解的充分性、任意其他光瞳因子分解或有限光子稳定性。[人工严审核对表](focused_shear/manuscript/AUTHOR_CLEAR_PUPIL_COMPACT_GREEN_FACTORIZATION_HUMAN_REVIEW_CHECKLIST.md) 是静态审查路线，不是已完成的人类独立验收。
## v176：透明圆孔的实际零空间与紧支撑伴随值域双向等价

[紧 L¹ 伴随有限测度的逆向真实律零方向](focused_shear/manuscript/SCIENCE_CLEAR_PUPIL_COMPACT_L1_ADJOINT_FINITE_MEASURE_CONVERSE_ACTUAL_NULL.md) 双复审。若 B∈L¹ 且支持在已知准入积、D=A*B 是有限实或复测度，则 D 消去每个实际真实 Fourier 频率、总质量为零并给出完整真实成像律零方向；非零实 D 可用 Jordan 正负质量归一化为正源对，复 D 不能直接视为物理正源对。关键是仅谱向平滑真实 C¹/W²,¹ 截止传递函数，系数交换残差一致趋零，避免将 B 与边缘发散的二阶导直接配对。

结合 v175，普通透明圆孔的准入谱段×闭圆盘中，**有限有符号测度 D 为完整实际成像律零方向，当且仅当 D=A*B，B 为同一准入积内紧支撑 L²（等价 L¹）密度。** 不涉及任意非有限的伴随分布。前向定理保留闭圆盘支撑，逆向可用任何空间紧支撑。Malgrange 常系数与椭圆适用条件的 [精确经典文献范围](focused_shear/manuscript/SCIENCE_PRIMARY_MALGRANGE_ADJOINT_RANGE_RUNGE_VARIABLE_CLEAR_SCOPE.md) 与光学实际变系数退化算子分开，不以此替代证明。闭准入积仅内部弱解推广及高阶光瞳因子分解还需独立审查。
## v177：连续谱函数完整信息分类与透明圆孔闭域 C² 弱方程

[透明圆孔和整数阶径向渐晕光瞳连续纯谱测试的完整充要分类](focused_shear/manuscript/SCIENCE_CLEAR_INTEGER_POLYNOMIAL_PUPIL_CONTINUOUS_PURE_SPECTRAL_EXACT_CLASSIFIER.md) 双复审。固定 m≥0 已知校准光瞳、未知任意真实正联合概率；在闭谱段连续的纯谱函数 f(s) 的真实入射积分恰可辨识当且仅当 f∈span{1,s^(2m+1)}，不限多项式。给定有限个独立连续谱目标 r_j 的真实积分，且值位于矩凸集相对内部，充要空间扩大到 span{1,s^(2m+1),r_j}。分布微分检测与真正相容的密度保留证成正等价源构造；不包括不连续端点函数或一般边界先验。硬环情况下目前连续纯谱测试**必要**空间至多为 span{1,log s,s,s³}，log 尚待单独结论，不能只凭多项式阈值直接推出。

[透明圆孔闭准入积 C² 原始测试弱方程充要定理](focused_shear/manuscript/SCIENCE_CLEAR_PUPIL_CLOSED_PRODUCT_C2_INTERIOR_WEAK_PDE_EXACT_TEST_CLASSIFIER.md) 双复审。p 的总阶≤2 导数在准入内部存在且连续延至整个闭准入积时，完整实际律能否确定其原始积分，充要为准入内部 weak A p=0。先向内收缩空间，控制交换残差再空间平滑；固定前述平滑后谱向向内仿射收缩及再平滑，得到整个闭准入积一致收敛的可配对测试，边界原子保留。无需 v175 的外部开邻域 PDE 延拓，而仍要求 C² 导数连续到边界；任意只在内部定义的弱解不涵盖。一般高阶光瞳 Green 分解及闭域推广仍为 HOLD，未当作完成。没有有限光子、中心化协方差或真实设备性能结论。

新增 [HST/WFC3 名义几何与阈值量级相容性](focused_shear/manuscript/AUTHOR_ANNULAR_HST_WFC3_NOMINAL_GEOMETRY_PLAUSIBILITY.md) 和 [经典硬环前向 OTF 归属](focused_shear/manuscript/AUTHOR_PRIMARY_CLASSICAL_ANNULAR_OTF_NORMALIZATION_SCOPE.md) 导航：不是实际仪器校准转换。
## v178：硬环孔径连续谱信息的完整二维相图（双复审通过）

[硬环全部连续纯谱标量完整充要分类与双阈值相图](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART.md)：固定已知标定硬环孔径 0<ρ<1，谱段 [L,S]，未知任意正联合谱–空间概率、真实单位入射和注册方形完整普通成像律。设 ℓ=(1−ρ)/2，u=(1+ρ)/2，连续纯谱函数的真实入射积分可辨识空间恰为：

\[
\mathrm{span}\{1,s\}
+\mathbf{1}_{\rho S<L}\mathrm{span}\{s^3\}
+\mathbf{1}_{\ell S<u L}\mathrm{span}\{\log s\}.
\]

两个截断间隙阈值独立，等号均不属于各自的可辨识一侧。以遮挡比 ρ 与谱宽比 Q=S/L 为轴，曲线 Q=1/ρ 和 Q=(1+ρ)/(1−ρ) 在 ρ=√2−1、Q=1+√2 相交。按不同区域，真实连续纯谱标量信息空间维数为 2、3 或 4；这不是实际望远镜光子预算或工程分辨率最佳值。

[严格交叉部分重叠的 log s 恢复及三次反例对 log 正交](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_STRICT_CROSS_COLLAR_AND_CUBIC_ORTHOGONALITY.md)、[交叉接触及重叠的实际正同律 log 反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_PURE_LOG_SCALAR_CROSS_CONTACT_OVERLAP_ACTUAL_ALIAS.md) 皆双复审。log 反例保留 1,s,s³，三次谱矩反例保留 log；因此不能通过混合两项逃避缺失方向。严格间隙时从真实中心原生解析延拓提取，不是实际截止外透射测量。经典数学/光学前向归属见[原始文献范围](focused_shear/manuscript/SCIENCE_PRIMARY_HARD_ANNULAR_LOG_SPECTRAL_ROW_BRANCH_SCOPE.md)。未证明任意联合混合谱–空间目标、真实有限光子精度或中心化协方差的统计结论。
## v179：硬环有限给定连续谱矩的信息增量

[有限个独立给定真实连续谱标量的完整相对内部分类](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CONTINUOUS_FINITE_SUPPLIED_SPECTRAL_MOMENTS_EXACT_RELINT_CLASSIFIER.md) 双复审。原来 v178 的纯谱连续空间为 W；若独立给出若干连续函数 r_j(s) 的真实入射积分，给定值在可行矩凸集相对内部，新的完整可辨识连续纯谱空间恰为 W+span{r_j}。充分性由已知标量相加；必要性在真正实际全律零方向的有限线性组合中取有限约束商空间，并以全谱段正密度保留+精确有限原子余项构成相容正概率。反例精确保留每一给定矩，原子部分原样保留，不假定完整谱边缘 q 已知，也不推广到凸集边界或混合测试/有限光子。

[已通过复审的完整相图人工复现核对表](focused_shear/manuscript/AUTHOR_HARD_ANNULUS_CONTINUOUS_PHASE_CHART_PROOF_REPRODUCTION_CHECKLIST.md) 是静态读证明路线图，覆盖真实物理传递、两条严格阈值和两个接触反例的正交性。不是新增光学实验或人类独立验收。
## v180：在同一真实入射预算下，额外理想谱标签的确切数量

[理想同核 HIT 谱标签与部分完整最小数量定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_IDEAL_SAME_KERNEL_HIT_SCALAR_LABEL_DESIGN_EXACT_MINIMUM_PARTIAL.md) 双复审。每个真实入射机会只有标签 HIT、剩余普通 HIT、真实 MISS 三种互斥完备结局（两个标签时四种），不增加光子或给未捕获光子加颜色。实际未归一化类别场的 DC/全位姿积分恢复真实类别质量（不是捕获条件归一化）。

任何一个基础律缺失的有界连续纯谱标量，可用合法的一条仿射匹配标签精确补充，最少一个；基础已识别则零。两项 s³、log s 都缺失时，两条互斥匹配标签在任意谱宽均足够。设 B=S/L，M=min{1/ρ,(1+ρ)/(1−ρ)}。若两项缺失但 B<M²，以 √(LS) 作界的一个确定性半开区间标签已足够（两个子谱段均严格分离）；恰需一个。更宽 B≥M² 的任意自由谱掩模完整律最小数仍只知 1 至 2。四个 DC 标量行的反例仅是有限摘要，不是完整场下界。

[固定确定性连续谱区间划分的完整精确最小数](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_IDEAL_CONTIGUOUS_SPECTRAL_HIT_PARTITION_EXACT_MINIMUM.md) 双复审。若需同时确定 s³ 与 log s，每个非空正宽区间端点比必须且只须严格小于 M，因此 **J_min=⌊log B/log M⌋+1，额外 HIT 标签为 J_min−1**，等比划分恰可达到，包括 B 恰为 M 的整数次幂时的严格边界。必要性使用失败谱段内部真实同律正概率反例，在接触时亦成立，完整所有类别场、每个类别质量及真实 MISS 均保持。只限制连续区间划分，不是任意谱掩模最小数或实际光子统计定理。

[经典谱权重及互补光子路由](focused_shear/manuscript/SCIENCE_PRIMARY_TORRADO_WANG_SPECTRAL_WEIGHTING_AND_EXHAUSTIVE_PHOTON_ROUTING_SCOPE.md)、[JWST MIRI 经典等比谱通道](focused_shear/manuscript/SCIENCE_PRIMARY_WELLS_WRIGHT_EQUAL_MULTIPLICATIVE_SPECTRAL_PARTITION_SCOPE.md) 为现有原则先例，真实设备不同于本理想同核结局记录，不能由此宣称仪器适用或性能提升。
## v181：不连续谱支撑真实恢复充分条件，以及谱二着色的几何局限

[已知不连续紧谱支撑的实际位姿律恢复](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_DISCONNECTED_COMPACT_SPECTRAL_SUPPORT_SHIFT_SEPARATION_SCALAR_RECOVERY.md) 双复审。已知紧集 E（或已知类别的谱支撑闭包）、未知真实质量及空间分布时，若 E 诱导的两类清孔径截止集合紧且互不相交，可把实际频率阈值分成有限纯类型簇；在相邻真实间隙中推断实际清孔径和的激活部分解析律相减，恢复全外清孔径贡献及 E[s³]。交叉阈值 ℓ/s 与 u/s 的紧集合互不相交时，类似有限部分重叠簇给出 E[log s]；真实饱和质量为实数，而原生对数系数为纯虚，故无需已知子群质量。即使不连续支撑整体没有一个全局间隙，也可在这些严格条件下恢复两项。不是额外测量各个光学分量。

若两色分配覆盖整个对数谱段宽 W，设 a=−logρ,b=log(u/ℓ)，W≥2min(a,b) 时，两类支撑的**闭包**不可能同时满足上述两种位移分离。此结论仅排除此充分构造，不是任意掩模的全律必要条件。点态颜色翻转也不充分：a=b 的接触宽半开交替区间虽然翻转正确，真实接触连续谱反例仍能在单一区间中产生同律混叠。

[独立组合数学二着色奇偶判据](focused_shear/manuscript/SCIENCE_LOG_SPECTRAL_SHIFT_GRAPH_MEASURABLE_TWO_COLOR_PARITY_COMBINATORIAL_ONLY.md)：W≥a+b 时，两位移均点态翻转的可测二着色存在 iff a/b 的最简有理分子分母均为奇数。此为圆周旋转 Fourier 算子性质，不是光学可辨识定理。[经典旋转图及相关影像先例](focused_shear/manuscript/SCIENCE_PRIMARY_CONLEY_MARKS_TUCKERDROB_ROTATION_PARITY_DISCONNECTED_GAP_SCOPE.md)。[理想谱标签数量人工核对表](focused_shear/manuscript/AUTHOR_IDEAL_SPECTRAL_HIT_LABEL_AND_PARTITION_MINIMUM_PROOF_CHECKLIST.md) 静态读证明，无实际人工验收或执行。任意掩模宽带最小数仍未决；不涉及有限光子或设备性能。
## v182：一条谱标签的任意固定有限中心 Taylor 摘要无法同时提供两个标量

[任意已知可测标签 h 的有限中心展开障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ONE_TAG_FINITE_CENTRAL_JET_SUMMARY_CUBIC_LOG_OBSTRUCTION.md) 双复审：即使取所有角方向，在任意固定有限阶的真实推断中心有符号原生展开中，单个同核 HIT 标签的摘要不能同时确定全部真入射的 s³ 和 log s 标量。证明用空间最高齐次项与拉普拉斯后代行关系，若 1,h,s,sh 独立则有限组合纯谱只剩其标量张成；若相关则在开谱区间 h 为分式线性，有限行在该区间有理而不可能等于 log。有限联合原子正归一化对可保持全部指定有限摘要。

这**不是**完整 T/O/M 光学场等价反例，也不意味着无限中心 Taylor 展开或非局部实际截止场无法恢复两项；v180 中等谱宽一标签完整场成功正说明此差别。仍不能断言宽谱段任意自由掩模最少两条标签。没有有限光子统计结论。
## v183：固定正幂谱标签的真实完整类别场反例

[固定 h(s)=(s/S)^β 的双交叉宽谱带对数标量反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_POSITIVE_POWER_MASK_DOUBLE_CROSS_WIDTH_ACTUAL_LOG_ALIAS.md) 双复审。已知校准硬环、任意未知正联合源、固定 β>0，同一物理光学核且单条理想颜色 HIT 标签，若 **S/L>(u/ℓ)²**（严格），存在实际归一化正源对，完整总场、标签 HIT、剩余 HIT、真实 MISS 全部完全一致，而真入射 E[log s] 不同。六行原始与幂加权 Mellin 消去、精确余子式非抵消与双交叉对数支撑卷积构造，不需要数值找解。严格余量允许紧支撑平滑，真质量零的有符号密度可由正保留归一化。

β=2/3 时三次谱矩由标签的一次/零次实际行直接确定，但对数谱矩仍混叠。这是真正完整类别场、特定掩模的下界，不是仅有限摘要；没有结论适用于等号、所有任意多项式/有理/自由掩模，因此宽带自由单标签可否成功仍未解决。不涉及实际设备或有限光子统计。
## v184：有限实幂标签组合的宽谱真实反例；标签可确定信息的保守下界

[固定有限实幂组合掩模的真实谱对数反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_FINITE_REAL_POWER_MASK_STRICT_MULTIPLE_CROSS_HULL_LOG_ALIAS.md) 双复审。已知合法单标签 h(s)=Σ c_j s^β_j∈[0,1]（谱段正故负幂也允许，但总路由不为负），将不同指数与 0 合并共 m 项。若 S/L>(u/ℓ)^m 严格，存在真正正归一化源对，全部实际标签 HIT、普通 HIT 及 MISS 完整律完全相同而 E[log s] 不同。通过真实 Mellin 幂权行同时消去、端点非抵消及 m 重交叉支撑构造。不是任意自由标签最少数量下界；等号尚未证明。

[固定已知标签的保守可辨识纯谱空间 W+hW](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_KNOWN_HIT_MASK_CERTIFIED_SCALAR_LOWER_SPACE_W_PLUS_hW.md) 已复审。由实际总场得 W、标签场作用于正子测度 hP，真实类别质量可从实际场求得，再用同型定理，故至少 W+hW 中所有行成立。正幂标签无条件给 1,s,s^β,s^(β+1)，两独立严格几何阈值另给三次和对数相关行。**没有证明 W+hW 就是完整空间**，也不能由此推断自由设计失败。不涉及真实设备或有限光子精度。
## v185：不连续双谱岛在阈值接触时仍可确定对数；固定正幂标签的双宽度精确接触反例

[两条已知互离窄谱岛的真实对数矩恢复与特定三次矩反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_TWO_DISCONNECTED_SPECTRAL_ISLANDS_LOG_RECOVERY_PIVOT_CUBIC_ALIAS.md) 双复审。任意两个已知互离有序紧谱括号，各自端点比严格小于 u/ℓ，即使合并谱支撑的位移截止集合接触/重叠，实际推断的交叉函数在两个受保护分支间隙可分别得到每岛质量及 log s 积分，允许谱端点原子。并在 ρ=√2−1 的特定两岛 E=[3a/4,a]∪[Ra,5Ra/4]（R=1/ρ=u/ℓ）同时清孔/交叉截止接触时，给出实际完整光学律等价正源，三次谱矩不同而对数仍确定。源严格在两岛支撑，未填补间隙，不需要已知谱边缘。该结论不是任意多岛或任意掩模最少数。

[固定正幂标签的精确双交叉宽度接触反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_POSITIVE_POWER_MASK_DOUBLE_CROSS_CONTACT_ENDPOINT_SUPPRESSED_ALIAS.md) 双复审。S/L=(u/ℓ)^2 时不存在额外平滑谱宽，于是通过端点高阶压零的四清孔模板、两交叉行联立与严格余子式非抵消，构造在真实闭双交叉谱段内有界连续且无端点原子的实际有符号谱密度，保持全部真实单位质量及完整 T/O/M 律，但真入射 log s 不同。这是固定 h=(s/S)^β、β>0 的精确双宽度接触情况，不是单交叉接触、任意掩模最少数或有限统计。更强严格单交叉宽度方案还在复审。
## v186：任意固定正幂标签在严格单交叉重叠均有真实对数反例

[固定 h(s)=(s/S)^β, β>0 的严格单交叉宽度完整类别律反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_POSITIVE_POWER_MASK_STRICT_SINGLE_CROSS_HULL_ACTUAL_LOG_ALIAS.md) 双复审。相比 v183 严格双宽度、v185 精确双宽接触，本定理显著收紧：从 **S/L>u/ℓ** 起就存在真实正归一化源对，使实际总、标签、剩余普通 HIT、真实 MISS 全部完整观测律相同，而真入射 E[log s] 不同。该掩模固定正幂；β=2 或3 时三次谱矩直接可得但 log 仍混叠。分别对原始及已标记真实交叉传递函数构造有理基系数消去，低分支只用作数学秩证明而非物理观测；单交叉支撑与严格谱宽平滑构成真源。**恰好单交叉接触等号尚未核验**，并未证明任意非幂标签或自由标签最小数。

[已知非恒定谱存活率的真入射标量充分空间与有界比标签方案](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_KNOWN_SURVIVAL_TRUE_INCIDENT_SCALAR_SUFFICIENT_ROWS_DIRECT_MASK.md) 复审：实际总场/标签场是 ηP 和 ηhP 的响应，可确定有效的预窗口类别质量（并非捕获计数条件归一化）。span{1}+ηW+hηW 充分，若 f=c+ηw₀+ηg、g 为有界实函数则合法仿射路由直接给真入射目标。若有效谱边缘另外完全识别，则 η>0 可精确除以 η，真单位质量给盲色总质量而非分布。此处未证明任意 η 的完整分类或有限信噪比鲁棒性。
## v187：任何预先固定有限个非负实幂组合标签在严格交叉重叠区域仍可能缺失 log

[有限非负实幂共同谱掩模空间的严格单交叉宽度完整类别场反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_NONNEGATIVE_POWER_MASK_FAMILY_STRICT_SINGLE_HULL_LOG_ALIAS.md) 双复审。固定有限个不同指数 0,β₁,…,β_r（β_i>0），任意预先固定有限条合法颜色 HIT 标签掩模位于它们的实线性张成（总函数合法、互斥掩模和≤1），则 **S/L>u/ℓ 严格重叠**时，存在同一正归一化源对，真实全部类别场（总、每个标签、剩余 HIT、MISS）均完全相同，而真入射 E[log s] 不同。此谱宽条件不随固定有限幂个数增加；并不是对任意自由标签、任意连续/解析函数或无限掩模类的下界，直接匹配 log 标签在有限幂张成之外。每个加权交叉本征系数数学消去，解析低分支仅用于秩，不是实际测量；源构造最终只需单交叉支撑。负幂单交叉推广及单交叉精确接触仍独立待审。[有限 Müntz/Chebyshev 经典数学归属](focused_shear/manuscript/SCIENCE_PRIMARY_MUNTZ_CHEBYSHEV_MOMENT_RANK_FIXED_MASKS_SCOPE.md)。无新光学执行或有限计数性能推断。
## v188：固定正幂标签的单交叉精确接触，以及含负幂的固定有限标签家族严格宽谱反例

[固定正幂的单交叉精确等号反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_POSITIVE_POWER_MASK_EXACT_SINGLE_CROSS_CONTACT_LOG_ALIAS.md) 双复审。对 β>0、h=(s/S)^β，B=S/L=u/ℓ **恰好单交叉临界等号**，在无平滑谱宽余量时仍由端点高阶压零的两套模板、交叉系数消去、半整数原函数排除纯端点 delta、非零目标配对，构造真实完整 T/O/M 同律正源而 log 谱矩不同。结合 v186 严格重叠证明，固定正幂单标签下 log 恰在 B<u/ℓ 严格分离可确定，B≥u/ℓ 则有正同律反例。此结论仅固定幂单标签，不是任意自由标签。

[含负幂的固定有限实幂谱标签家族严格单交叉支撑反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_REAL_POWER_MASK_FAMILY_STRICT_SINGLE_HULL_LOG_ALIAS.md) 双复审，推广 v187 非负幂至在正闭谱段定义的任意有限实幂组合合法互斥标签家族。严格 B>u/ℓ 时，存在同一个实际全类别律正源对、真入射 log 不同，且谱宽限制不随固定有限幂数增加。通过足够高的正阶参考、逆向有理递推极点消去及紧单交叉支撑，实际未使用负阶辅助低分支积分。并非所有自由掩模均失败；多个幂标签在恰好等号的推广尚待证明。未涉及实际硬件、有限光子或协方差统计。
## v189：已知严格正非恒定谱存活率时的真实入射连续纯谱空间

[已知严格正连续 η 的完整真入射标量充要分类](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_KNOWN_POSITIVE_SURVIVAL_CONTINUOUS_PURE_INCIDENT_SCALAR_EXACT_CLASSIFIER.md) 双复审。固定已知标定硬环及已知谱段，η 在整个闭谱段连续并有正下界，真入射正联合概率 P 总质量为 1。实际未归一化普通光学响应作用于 E=ηP，真实有效预窗口质量可由完整 DC 推断，而非捕获条件下归一化。

精确可辨识的真入射连续纯谱测试空间是 **span{1}+ηW**，W 是 v178 的双阈值谱信息空间。证明既考虑有效测度真实全律零方向约束，也独立要求真质量为零的差分 ∫η⁻¹dD=0；通过有限函数泛函商空间和有界除 η 的正保留构造，阈外存在真正同律源。若独立给定有限连续真入射谱标量 r_j、其值位于可行凸集相对内部，则再加入 span{r_j}。不要求额外存活测量，更不把有效谱矩当成真实谱矩。不能外推 η=0、无正下界、谱矩边界、混合空间目标或实际有限光子。
## v190：有限非负幂标签在精确接触仍失去 log；直接 log 标签也可能失去三次矩；精确可辨识性并不连续

[有限非负实幂标签家族单交叉精确接触反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_NONNEGATIVE_POWER_MASK_FAMILY_EXACT_SINGLE_CONTACT_LOG_ALIAS.md) 双复审：任意预先固定有限条合法同核颜色 HIT 标签，均在有限个 {1,s^β_i} 正幂张成中，当 B=S/L=u/ℓ 时也存在真实所有类别律相同、真入射 log 不同的正单位源对。多行模板和半整数原函数排除纯端点 delta，端点高阶压零给实际 C¹ 谱密度严格闭单 hull 支撑，不需要额外平滑宽度。结合 v187，有限家族对 log 的严格分离条件是必要及充分，等号失败。含负幂的等号推广另待审。

[直接仿射 log 标签的严格清孔径重叠三次矩反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_DIRECT_AFFINE_LOG_MASK_STRICT_CLEAR_OVERLAP_ACTUAL_CUBIC_ALIAS.md) 双复审：固定合法 h=log(s/L)/log(S/L) 直接给真实入射对数标量，但 ρS>L 严格重叠时，存在实际 T/O/M 完整类别场均相同、真实 E[s³] 不同的正源。真实 Mellin 对数权导数及两个清孔径支撑位移、独立秩证明；恰好清孔径接触等号未解决。该结果不是任意自由设计的一标签下界。

[精确可辨识性的掩模空间不连续与确定性歧义宽度](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_BERNSTEIN_MASK_EXACT_ID_DISCONTINUITY_DETERMINISTIC_AMBIGUITY_WIDTH.md) 双复审：严格交叉重叠时，直接 affine-log 标签精确可辨识；一列合法 Bernstein 多项式标签可一致收敛至它，但每个有限多项式标签仍有真实标签完整律反例。然而任何同律对的 log 差异的确定性上界随 O(1/n) 趋零，实际每真实位姿的分类概率 TV 也趋零。**精确可辨识的布尔性质不连续，不等于现实统计风险不连续或非零病态误差。** [Bernstein 原始逼近和谱响应匹配先例](focused_shear/manuscript/SCIENCE_PRIMARY_BERNSTEIN_POSITIVE_APPROXIMATION_EXACT_SPECTRAL_MATCHING_SCOPE.md)。无硬件、计数或中心化协方差结论。
## v191：含负幂的固定有限谱标签家族也在单交叉精确接触失去 log

[全实幂家族的单交叉接触完整类别场反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_REAL_POWER_MASK_FAMILY_EXACT_SINGLE_CONTACT_LOG_ALIAS.md) 双复审。固定合法有限条互斥谱 HIT 标签，位于 1 与有限个互异**实数**幂 s^β 的共同张成（包括负幂，s≥L>0，实际总路由始终合法）。B=S/L=u/ℓ 的精确等号时，存在真正规一化正概率对，所有实际类别完整场完全一样而 E[log s] 不同。高正阶参考消除负幂辅助积分风险，逆推有理简单极点由前置因子抵消，端点压零和半整数原函数使真实谱密度在准确闭支撑 C¹、无额外平滑宽度或 delta 原子。

结合 v188 严格重叠反例，**固定任意有限实幂标签家族下纯谱 log 的完整可辨识阈值为 B<u/ℓ；接触或超过均存在真实完整律反例。** 这并不排除直接 affine-log 标签（它不在任何有限实幂张成）或其他任意自由掩模恢复，不涉及有限光子或仪器硬件。所有结论只限已知校准理想同核真实类别律和广义正联合源。

## v192：直接对数标签的三次谱矩阈值在清孔径接触等号处闭合

[精确清孔径接触实际反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_DIRECT_AFFINE_LOG_MASK_EXACT_CLEAR_CONTACT_ACTUAL_CUBIC_ALIAS.md) 数学与物理范围双复审。已知理想硬环孔径、固定合法直接 log 谱 HIT 标签，log 由真实标签质量识别；ρS=L 时存在实际完整 T/O/M 律相同而 E[s³] 不同的正源对，普通有界闭支撑谱密度、无端点原子。结合 v190 严格重叠及严格分离充分性，**这个固定标签的三次谱矩恰在 ρS<L 可识别**，不是对任意掩模自由设计的下界。无计数、硬件或中心协方差结论。

## v193：双闭谱岛的三次谱矩精确分类及单色例外

[双窄闭谱岛定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_TWO_NARROW_CLOSED_ISLANDS_EXACT_CUBIC_AND_SINGLETON.md) 双复审：已知完整非退化 [a,b] 与 [c,d]（b<c），每段比率均严格小于 1/ρ，E[s³] 可识别当且仅当 [a/ρ,b/ρ]∩[c,d]=∅。两种接触方向和内部重叠均有真实完整律正源反例，不在空白谱段补源。若有一段是双方已知的真正单色原子，独立的截止边缘隔离反而可恢复三次矩，即使位移凸包相交。不能推广到只有相同凸包的任意集合。[原始文献比较](focused_shear/manuscript/SCIENCE_PRIMARY_DISCONNECTED_SUPPORT_CONTACT_MOMENT_SCOPE_UPDATE.md) 非穷尽、无优先权断言。

## v194：任意有限闭区间谱支撑的精确三次矩判据与孤立单色链

[有限区间与暴露单色链定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_INTERVALS_EXACT_CUBIC_AND_EXPOSED_SINGLETON_CHAINS.md) 双复审：已知实际完整非退化闭区间并集 C，E[s³] 恰在 C∩(C/ρ)=∅ 时可识别；相交/接触可在真实允许支撑内构造正源完整律反例。若另有有限孤立单色原子，只要 C 与位移不交、每条最大几何链 a0,a0/ρ,…,am 至少一端暴露（ρa0∉C 或 am/ρ∉C），就能由真实截止边缘剥离，仍识别三次矩。两端均覆盖仅表示此剥离证明不够，不等于存在反例。不涉及计数、硬件或协方差。

## v195：固定三次幂与对数混合标签在足够宽谱带中的实际歧义

[两标量同律反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_AFFINE_CUBIC_LOG_MASK_WIDE_ACTUAL_TWO_SCALAR_ALIAS.md) 双复审：固定合法 h 为 A s³+B log s 的仿射变换，A、B 均非零。若 W=log(S/L)>2(d+b)，其中 d=−logρ、b=log(u/ℓ)，存在真正的规范化正源对，完整 T/O/M 律相等、E[s³] 与 E[log s] 均不同，但标签线性组合恰相消。用真实裁剪响应及紧支撑 Mellin 余项消去；若基线任一标量已有可辨识性，则混合标签可恢复另一个。宽谱带条件只是充分条件（例如 ρ=1/2 时 S/L>36），等号和中间带宽未决定；不等于任意自由设计标签下界。[经典线性谱响应匹配与完整律区别](focused_shear/manuscript/SCIENCE_PRIMARY_COMBINED_SPECTRAL_TARGET_WEIGHTING_VS_FULL_LAW.md)。无计数、硬件和协方差。

## v196：真实交叉孔径边缘消除全部多原子单色链

[半整数幂交叉边缘定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_MULTIATOM_CHAINS_ACTUAL_CROSS_HALF_POWER_ISOLATION.md) 双复审：C 为实际有限闭区间、C∩(C/ρ)=∅；真实裁剪交叉场的孤立下/上截止分别出现相反侧 3/2 次幂边缘，即使两个原子边缘重合仍能分别隔离。由此所有至少两个单色点的比例链均可剥离，哪怕两端清孔径阈值都覆盖。孤立单色点若四个伴随色均在 C，此方法未决定；在 R_X²=R_C 或 R_X=R_C²（R_C=1/ρ, R_X=u/ℓ）的特殊关系下该残例不可能，得到混合有限支撑完整判据。不是通用残例反例。[切触幂律经典文献](focused_shear/manuscript/SCIENCE_PRIMARY_DISK_TANGENCY_HALF_POWER_ISOLATED_SPECTRAL_ATOMS.md)。

## v197：四伴随色覆盖的单点残例也可精确移除

[混合截止簇与加权关联图](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_RESIDUAL_ATOM_EXACT_REMOVAL_AND_WEIGHTED_INCIDENCE.md) 双复审：C∩(C/ρ)=∅ 时，真实裁剪场的频率间隙差分给出混合截止簇，双方向保持同一空间相位，利用偶部提取特征函数。只有一个残余单色原子时，即使四个伴随色均在 C，也能由其对应低区间的纯外截止与混合内截止关系消去原子。多个残余原子产生以连续谱区间为顶点的加权关联关系，满列秩（特别是底层无环多重图）充分保证三次谱矩识别。**秩不足尚不代表实际同律歧义。** 不涉及有限计数或硬件。

## v198：新增真实交叉解析行，可恢复两个秩亏图残余原子

[交叉频率间隙与 log 解析行](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_TWO_RESIDUAL_ATOMS_ACTUAL_CROSS_ANALYTIC_RANK_RESCUE.md) 双复审：除 C∩(C/ρ)=∅ 外，还要求 C∩(C/R_X)=∅，R_X=u/ℓ。若剥离后最多两个残余孤立单色点，真实交叉场双边解析延拓给出饱和/部分/截止聚合及 log 加权解析行，即使两个原子共享全部伴随区间，DC log 系数不同也足以消去二者、恢复三次矩。ρ=1/2，原子 2 与 11/5 有真实允许谱支撑实例，关联矩阵秩亏但仍可恢复。一般增广秩仅充分，三平行边矩阵秩亏不是同律反例。[经典加权图秩文献](focused_shear/manuscript/SCIENCE_PRIMARY_ZASLAVSKY_GAIN_GRAPH_WEIGHTED_INCIDENCE_SCOPE.md) 无新颖性或硬件断言。

## v199：固定混合标签的严格双重叠边界已压到单阈值最大值

[精确紧支撑 Mellin 局部化](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FIXED_AFFINE_CUBIC_LOG_MASK_STRICT_BOTH_OVERLAP_ALIAS.md) 数学与物理范围双复审。对已知硬环孔径、固定任意合法 A s³+B log s 仿射标签（系数均非零），只要 W=log(S/L)>max(d,b)，d=−logρ，b=log(u/ℓ)，就有实际完整 T/O/M 同律正源对，两个真实标量均不同且线性组合相消。十二行有理秩、有限 Laplace 共轭/重复节点插值、零点整除保持实际窄带紧支撑，较 v195 的 2(d+b) 严格改进。W<max(d,b) 时基线至少一个目标已知，混合标签就能给另一个。**最大阈值精确接触 W=max(d,b) 尚未解决。** 例如 ρ=1/2，S/L>3 固定混合标签失败，但 3<S/L<4 另一个自由设计分段标签仍成功，因此不是任意标签下界。[经典插值与紧支撑数学依据](focused_shear/manuscript/SCIENCE_PRIMARY_HERMITE_MALGRANGE_COMPACT_LAPLACE_JETS_SCOPE.md)；[相关工作层级](focused_shear/manuscript/AUTHOR_PURE_SPECTRAL_THRESHOLD_MASK_ENDPOINT_LOCALIZATION_RELATED_WORK.md)。

## v200：有限闭区间与任意有限单色点混合支撑的精确三次矩分类

[完整混合有限支撑定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_MIXED_SUPPORT_EXACT_CUBIC_UNDER_CROSS_SEPARATION.md) 双复审：设 C 为真实完整闭区间并集，另有有限孤立单色原子。只要 C∩(C/R_X)=∅（R_X=u/ℓ），**每个单色点的完整空间测度均由普通完整律识别**，无需清孔径分离或图满秩。真实交叉频率间隙的解析行给出最低伴随区间出边组的共同部分重叠原生场；双侧解析唇平均严格恢复饱和、部分、截止的真实裁剪交叉场，再按有限最外截止依次剥离。故在此交叉分离条件下，E[s³] 恰在 C∩(C/ρ)=∅ 时识别，任意有限图环和平行边不再受行数约束。交叉连续谱重叠仍未分类，非任意紧支撑/计数/硬件结论。[标量紧支撑唯一性与截止剥离文献范围](focused_shear/manuscript/SCIENCE_PRIMARY_CROSS_NATIVE_CONTINUATION_FINITE_CUTOFF_PEELING_SCOPE.md)。

## v201：实幂函数比值标签的严格交叉重叠歧义

[固定合法比值谱标签的实际同律反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_REAL_POWER_RATIO_MASK_STRICT_CROSS_LOG_ALIAS.md) 双复审：h=p/q，p,q 均有限个实幂的和，q 全谱带非零。S/L>R_X 时，通过真实多幂加权零场、保持严格实际支撑的对数谱平移与分母加权，构造完整 T/O/M 律相同但真实 E[log s] 不同的正源。包括 s/(1+s) 等不属于有限实幂张成的解析有理标签。等号另待证明，非任意解析标签。

[混合 cubic/log 精确接触方法障碍](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_MIXED_MASK_EXACT_CONTACT_METHOD_OBSTACLES.md) 双复审仅为方法限制，不能当作同律反例或恢复证明。[真实科学动机：标准谱带和积分通量](focused_shear/manuscript/SCIENCE_PRIMARY_PURE_SPECTRAL_STANDARD_BAND_FLUX_MOTIVATION.md) 及 [v199–200 理想物理模型范围](focused_shear/manuscript/AUTHOR_V199_V200_STATIC_PHYSICAL_SCOPE.md)：没有现实器件校准或有限计数验证。

## v202：实幂比值标签的精确交叉接触也存在真实歧义

[等号接触的实际 log 反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_REAL_POWER_RATIO_MASK_EXACT_SINGLE_CROSS_CONTACT_LOG_ALIAS.md) 双复审：对于固定合法 h=p/q（分子分母有限实幂和、q 非零），S/L=R_X 的真实闭谱带也可构造完整类别律相同而 E[log s] 不同的正源。提高端点消零阶数，额外多项式变换消去分母中非恒定幂的对数矩，保留恒定项的非零差；最终普通 C¹ 紧支撑密度、无端点 delta 或额外谱宽。结合严格重叠 v201 与基线，**该固定标签子类 log 精确可识别当且仅当 S/L<R_X**。非任意解析标签或任意自由设计下界，混合 cubic/log 接触仍未决。

## v203：连续谱交叉重叠时仍可分离真实出边与残余环组

[交叉阈值连通分量及环组充分条件](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CROSS_OVERLAP_COMPONENT_GROUPS_AND_LOOP_SUFFICIENT_GUARDS.md) 双复审。允许 C 与 C/R_X 实际重叠；按 E∪E/R_X 的连通分量划分，顺序分离出边非环组，真实裁剪交叉场与聚合均为零，孤立原子逐个消去。残余环组的真实交叉响应支撑在不交的物理频率段 [ℓ/β_q,ℓ/α_q]，由饱和和截止实现分别零场。组内原子若交叉伴随色至少一个不在该组连续谱，或组谱宽比<R_X（分量宽比 β_q/α_q<R_X² 足够），可剥离。若全部原子已消去，原始连续谱 C∩C/ρ=∅ 则识别三次矩；回到原完整律时必须保留原连续谱差，不误删。宽环组且覆盖的情况未决定，**不是同律反例**。

## v204：任意固定有限实幂比值标签家族仍无法突破 log 交叉阈值

[有限排他谱标签家族的公共乘子定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_EXCLUSIVE_RATIO_MASK_FAMILY_COMMON_MULTIPLIER_LOG_ALIAS.md) 双复审：固定有限合法标签 h_i，若有一个非恒零有限实幂多项式 q，使逐点 qh_i=p_i 仍为有限实幂和，则在 S/L≥R_X 时存在同一真实正源对，所有完整 T_i/O/M 律均相同而 E[log s] 不同。允许 q 在个别点零，只用乘法不用除法；有限有理标签公共分母是特例。故**在这个固定有限家族内，增加任意有限标签数也无法跨越交叉阈值**，不等于任意自由设计标签下界，直接 log 匹配标签不属此类。[经典 Fano 共振有理谱响应模型](focused_shear/manuscript/SCIENCE_PRIMARY_RATIONAL_FANO_RESPONSE_IDEAL_MASK_SCOPE.md) 仅动机，非现实同核器件验证。

## v205：宽残余环组可提取两个真实 Fourier 圆零点，仍不是完全恢复

[实际交叉场半整数阶余项约束](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_BROAD_LOOP_TWO_FOURIER_CIRCLE_ZEROS_AND_METHOD_LIMIT.md) 双复审。真实裁剪交叉核具有统一 C^(1,1/2) 余项，对有限有符号联合测度支配收敛可隔离匹配单色点的左右截止边缘，不需要无连续谱覆盖的保护间隙。因此该原子空间特征函数必须在 |k|=ℓ/s 与 |k|=u/s 两圆都为零。**不推出整个特征函数为零，也不构成完整律反例。** 更高阶截取及重复分割的方法障碍另有界定；宽覆盖环组一般未解决。[解析非有理 etalon 光谱学原始文献比较](focused_shear/manuscript/SCIENCE_PRIMARY_ETALON_ANALYTIC_MASKS_SPARSE_SPECTROSCOPY_SCOPE.md)，其标量稀疏先验与本项目任意联合形态不同。

## v206：单个交叉伴随色附近的联合谱光滑性足以完全恢复原子

[实际平滑背景与半整数幂边缘定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ATOM_RECOVERY_ONE_TV_CINFTY_CROSS_COMPANION.md) 双复审：孤立谱原子任一个交叉伴随色附近，若除可选的精确配对原子外，实际连续谱差的空间有符号测度密度在总变差意义下局部 C∞，则变量替换 y=st 把真实裁剪交叉核作用变成固定域光滑积分。半整数截止边缘的任何有限阶非零 Taylor 系数都会导致高阶导数发散，故该原子完整空间测度确切恢复。若全部原子满足该条件且原连续谱清孔径位移不交，则识别三次矩。端点需真实零延拓的差连续谱光滑，而非仅带内光滑；标量谱边际光滑和固定有限阶不够推出此结果。不涉及仪器/计数验证。

## v207：对数多项式比值标签家族的互补三次谱矩阈值

[实际精确清孔径接触反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_LOG_POLYNOMIAL_RATIO_MASK_FAMILY_CUBIC_CLEAR_CONTACT_ALIAS.md) 双复审：固定任意有限合法互斥标签，公共非恒零乘子 q 与逐点 qh_i=p_i 都是 log s 的多项式（含有理对数标签）。在 ρS=L 或超过时，构造真实完整 T_i/O/M 同律正源对而 E[s³] 不同。任意有限阶 log 幂实际弱 Euler 消去、端点加阶和 Mellin 导数矩隔离均成立，无端点分布。严格分离时基线识别三次矩，故**此固定家族跨清孔径阈值无法识别三次谱矩**。和 v204 的实幂比值家族不能识别 log 互补，不声称这些对数标签也失去 log，更非任意自由掩模或现实有限计数结论。

## v208：完整全角度场下有限空间点谱切片无需连续谱正则性即可恢复

[全角度有限空间点切片定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_POINT_SLICE_ALL_ANGLE_CIRCLE_EXACT_RECOVERY.md) 双复审。真实宽带普通完整律推导匹配谱原子的两个 Fourier 圆上为零（v205）。若两种候选在该单色切片的空间测度均为有限点支撑，不要求已知点数上界、不要求局部连续谱光滑，只需一个完整圆，即可由经典整角度解析和优势指数证明差测度为零。其余连续谱可任意。非有限真值对任意弥散竞争者、非一般奇异支撑；无额外单色实测。

[有限阶联合密度及方向性 jet 证明](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_POINT_SLICE_TV_CK_WEAK_GAIN_VANDERMONDE.md) 也独立双复审：真实裁剪交叉 log 核有两个弱可积导数，局部 TV-C^k 密度产生实际 C^(k+2) 背景，有限点数 N 的方向 Vandermonde 给 k≥N−1 充分。完整全角度有限点情形由上述更强结果取消 k 假设；两阶平滑证明仍有效。[经典固定频率有限点源唯一性文献依据](focused_shear/manuscript/SCIENCE_PRIMARY_FIXED_FREQUENCY_CIRCLE_FINITE_POINT_UNIQUENESS_SCOPE.md)，新工作是实际宽带圆约束与精确恢复连接，不是经典 Fourier 唯一性本身。无物理计数或硬件。

## v209：有限平行空间线切片与带真实谱质量约束的单线真值

[完整 Fourier 圆上的平行线唯一性及单真值条件](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_PARALLEL_LINE_SLICES_AND_GUARDED_ONE_LINE_TRUTH_RECOVERY.md) 双复审：两种切片均在某有限条公共平行仿射线上，线上可为任意紧支撑测度，不限有限点。真实推断圆上相等，通过复角度解析延拓、最高线的指数衰减、紧支撑解析 Fourier 反演逐层剥离，整切片唯一。若仅真值为单线，竞争者任意紧支撑非负切片，但有独立约束其**同一谱色的真实入射质量不大于真值**，法向 Fourier 相位达到模长上界迫使质量相等并限制到有限格点平行线，进而也唯一。普通宽带总质量或捕获计数不是这个额外质量约束。无任意非平行/弥散竞争者无条件结论，不是实际复频率测量、硬件或有限计数结果。

## v210：交替谱条带的单标签设计突破此前单一连续分段范围

[真实交替条带联合恢复定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ONE_ALTERNATING_LOG_STRIPE_TAG_JOINT_RECOVERY_BEYOND_MIDPOINT.md) 数学与物理范围双复审。W=log(S/L)、d=−logρ、b=log(u/ℓ)，偶数 N 条等宽 log 条带 w=W/N，单个合法二元谱 HIT 标签交替选择；若 w<b、W−w<d、b/w 非奇整数，各类别凸包由清孔径分离恢复三次矩，真实交叉部分间隙解析行及阈值配对链恢复各条带 log。N=4 两窄带保护间隙不需非奇条件。**确切例子 ρ=1/4、S/L=5、N=4**，普通两个目标均缺失，超出旧连续中点分段充分范围 (5/3)²，却仍只需一个标签，且证实最少为一。半开端点只归一次，不虚构额外通道或光子。此为特定严格几何的正结果，任意更宽谱带的自由掩模最优数仍开放。

## v211：不等宽四条带将单标签恢复范围进一步扩大

[不等宽谱条带充分推论](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_UNEQUAL_FOUR_STRIPE_ONE_TAG_WIDE_JOINT_RECOVERY.md) 双复审：b<d 且 W<min(d+b,4b)，选择首尾宽度 x 满足 max(W−d,(W−2b)/2,0)<x<min(b,W/2)，中间宽度 y=(W−2x)/2。按 x,y,y,x 真实半开交替标签分配，类别凸包严格清孔径分离恢复三次矩，各类别两条窄谱带独立交叉间隙恢复 log。**明确例子 ρ=1/4、S/L=13/2**，不在此前连续中点和等宽条带已证充分条件内，仍可联合恢复且最少一标签。严格充分范围，不宣称任意带宽最优或接触等号，非现实计数/硬件。

## v212：真实圆约束下两条新的受限原子恢复结论

[公共面积零支撑与双圆单线真值](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ATOMIC_CIRCLE_COMMON_NULL_SUPPORT_AND_ONE_LINE_STRIP_TRUTH.md) 双复审：1）两种候选的共同紧支撑面积零且补集连通（含无闭环的嵌入有限线段森林），有限测度满足 H^(-3/2)，由经典 Sylvester 定理和实际宽带推断圆零点恢复整切片。要求两世界的**并集**满足此条件，非任意奇异支撑。2）单线正真值与任意非负紧竞争切片，若竞争者限制于真实横向闭带 |n·x−h|≤2πs，即使未知单色入射质量，两个实际 Fourier 圆的法向余弦差在该带非负，迫使有限三条平行线，再由圆唯一性恢复全切片和质量。含闭带端点；不推广带外、任意弥散或计数。经典唯一性而非新发现：[原文定理与严格支撑条件](focused_shear/manuscript/SCIENCE_PRIMARY_SYLVESTER_COMMON_NULL_SUPPORT_SEGMENT_FOREST_SCOPE.md)。

## v213：有限步进二元单标签的联合谱宽精确阈值（充要、含等号）

[完整精确分类与构造](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_SHARP_JOINT_CUBIC_LOG_WIDTH_THRESHOLD.md) 及 [真实必要性证明](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_JOINT_SHARP_NECESSARY_WIDTH.md) 数学与物理范围双复审。令 W=log(S/L)、d=−logρ、b=log(u/ℓ)，在已知理想硬环孔径与广义紧支撑正联合源下，**存在一个有限步进确定性二元谱 HIT 标签，能同时识别 E[s³] 和 E[log s]，当且仅当 W<d+min(d,b)。** 精确接触等号和超过均有此类每个标签的实际完整类别律反例（至少一目标不同）。必要性源自真实同色闭区间位移接触反例与原始边条 log 接触反例；充分性以不等首尾、等宽内部条带形成实际保护间隙与有序分支图，真实类别凸包恢复三次矩、交叉解析行恢复 log；实际边界原子只归一次。ρ=1/4 时精确 S/L<20/3，6.5 成功，20/3 等号失败；ρ=1/2 时 S/L<4。若两个基线均严格识别无需标签，否则在证明区内最少一标签。**此充要判据仅限有限步进确定性二元标签，任意可测、非二元或随机自由标签的宽带最优仍未知。** [真实端点范围](focused_shear/manuscript/AUTHOR_FINITE_STEP_BINARY_ENDPOINT_PHYSICAL_SCOPE.md)；[经典两距离染色文献比较](focused_shear/manuscript/SCIENCE_PRIMARY_TWO_DISTANCE_COLORING_FINITE_OPTICAL_SCOPE.md)。无实际器件验证、光子计数或优先权断言。

## v214：仅两个 Fourier 圆并不足以无条件识别点真值

[经典两圆数据局限](focused_shear/manuscript/SCIENCE_TWO_REAL_FOURIER_CIRCLES_ONLY_LARGER_MASS_POSITIVE_RADIAL_RIVAL.md) 双复审，仅限圆数据：任意 0<r1<r2，利用 Bessel J0 的负极小值后能量严格下降和小半径反向不等式，选择正环形混合精确匹配两圈，再增大质量得到与点真值两圆 Fourier 值完全相同的正紧支撑竞争者。窄环带平滑后可重算正混合权得到弥散竞争者；会超出之前横向带约束，不保证落在给定 K 内。**这不是完整宽带实际类别律反例，也不能推出三次矩失败或整体归一化场景相等。** 仅说明此前质量/位置约束不能由两个圆数据单独去掉。

## v215：有限步进确定性谱标签的最少附加标签数精确闭合

[三色周期条带与 0/1/2 精确最小值](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_THREE_CYCLIC_COLORS_EXACT_DETERMINISTIC_STEP_0_1_2_MIN.md) 数学与物理范围双复审。令 W=log(S/L)、d=−logρ、b=log(u/ℓ)。取 y=d/(3n+1.5)<b，在任意有限 log 谱带循环分配三色，末条允许截短，共享端点只归一次。各色清孔径位移严格分离，余量≥y/2；真实交叉阈值每族间隙至少2y、条带宽≤y，实际保护间隙和配对路径恢复 log。两个附加 HIT 标签加普通 HIT 和真实 MISS，每个真实入射只有一个排他事件。

**确定性有限步进排他标签的精确最少附加数：**

- W<min(d,b)：0；
- min(d,b)≤W<d+min(d,b)：1；
- W≥d+min(d,b)：2。

三个区间连同等号均已证明。这是上述特定标签类的充要最小值，不是任意可测、非二元或随机标签的普遍结论；广义宽带最少仍在1–2之间。[原文比较及优先权范围](focused_shear/manuscript/AUTHOR_BINARY_STEP_THRESHOLD_PRIMARY_CREDIT_AND_PRIORITY_SCOPE.md) 不宣称优先。无实际器件、有限噪声、计数或协方差结论。

## v216：闭合光滑空间边界的经典圆核及论文范围检查

[实际 Fourier 圆的 Dirichlet 法向迹判据](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_SMOOTH_SEPARATED_BOUNDARY_DIRICHLET_CIRCLE_KERNEL.md) 双复审：两世界共享有限条互不嵌套、正距离分隔的光滑 Jordan 边界。固定圆 Fourier 约束的有限测度零空间为内部 Dirichlet 对应特征空间的法向迹，使用经典辅助偏微分方程而非额外观测；两个真实圆的迹空间交为零则恢复原子，比如每个域至少一圈非特征值。闭合/嵌套示例仅圆数据反例，非光学完整律反例。

主线 [v215 精确最少标签物理校准清单](focused_shear/manuscript/AUTHOR_V215_STATIC_PHYSICAL_CALIBRATION_CHECKLIST.md)、[一手文献优先范围](focused_shear/manuscript/AUTHOR_V215_BOUNDED_PRIMARY_PRIORITY_SCOPE_ADDENDUM.md)、[独立论文量词和证明依赖检查](focused_shear/manuscript/AUTHOR_V213_V215_MANUSCRIPT_DEPENDENCY_QUANTIFIER_SCOPE_CHECK.md) 已归档，开始形成集中稿。理论理想条件、真实类别及先验严格保留，尚无测量验证或人类复现/优先权认证。

## v217：广义解析单标签的真实三次谱矩歧义与例外族

[解析掩模八函数 Wronskian 完整律反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_SINGLE_MASK_CUBIC_CLEAR_OVERLAP_ALIAS.md) 双复审。V4=span{1,s,s³,log s}，固定合法解析标签 h。若 V4+hV4 维数为8（不存在非平凡 A+hB=0，A、B∈V4），ρS>L 严格清孔径重叠时可在实际谱带内选择两端 Wronskian 非零的接触子带，共同弱 Euler 算子作用于真实裁剪 H 与 hH，端点 Green 通量构造完整类别律相同而 E[s³] 不同的正源。内部无需除以 Wronskian。精确接触还需要解析邻域和两端非零守卫；归一化 sqrt(1+c s²) 是满足独立性的非有理解析标签。**严格重叠中想用一个解析标签联合恢复，必须进入 V4 比值例外族。** 此方法不决定例外族、不主张任意解析标签皆失败，也不主张 log 必然歧义或任意可测/随机自由标签分类。无计数、硬件。

## v218：有限闭谱岛的对数谱矩完整充要分类

[最低谱岛真实部分交叉间隙剥离](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_FINITE_SPECTRAL_ISLANDS_EXACT_LOG_CLASSIFIER_AND_JOINT.md) 双复审。已知有限完整闭区间并集 C 和有限孤立谱原子，**E[log s] 可识别当且仅当每个非退化实际区间的宽度比严格小于 R_X=u/ℓ**，不要求所有交叉位移支撑彼此分离。对最低未处理谱岛 [a,b]，下一最低 c>b，真实频率间隙 max(ℓ/a,u/c)<t<u/b 仅该组部分交叉、其后皆截止；双边解析唇恢复真实裁剪组交叉零场、饱和给组空间聚合、DC 对数解析行给该组 log；仅从工作交叉场移除已经证明为零的组，依次剥离。每个单点谱原子完整空间测度也恢复。单一完整区间接触/超过阈值可嵌入真实正源 log 同律反例。联合三次矩+log 的充要条件是每区间窄交叉且 C∩C/ρ=∅。ρ≥√2−1 时，清孔径位移不交自动给窄交叉，故有限混合支撑三次矩分类在此区精确闭合。对只有相同凸包的任意孔洞集合不主张必要性，不涉及有限计数或硬件。

## v219：主定理的简明证明替代版本（结论不变）

[有限谱岛剥离简化证明](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_DETERMINISTIC_STEP_LABEL_MINIMUM_CONCISE_FINITE_ISLAND_PROOF.md) 双复审，依赖已双复审 v218。W<d+min(d,b) 时选相等首尾宽度 c∈(max(0,W−d),min(b,W/2))，偶数 N 条，内部等宽且 y<b。交替二元类别各包含凸包 W−c<d，恢复三次矩；每条实际谱岛宽度<b，直接由新 log 完整定理恢复各类别 log，不再需要复杂分支图和额外端点避碰。任意有限 W 的三色循环沿用清孔径严格余量，各窄谱岛直接恢复 log。必要性仍是真实原反例，故精确 0/1/2 完全不变。旧 v213/v215 证明与独立审查均保留。推荐核心论文采用较短证明，不推广任意标签或现实有限剂量。

## v220：解析比值例外族再缩小，分母含对数时严格交叉重叠存在真实 log 歧义

[15 行实际幂及 log 加权零场](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_V4_RATIO_LOG_DENOMINATOR_STRICT_CROSS_LOG_ALIAS.md) 双复审：固定合法 h=A/B，A、B∈V4，B 的 log 系数非零（分母可能在谱点为零，但使用逐点 hB=A 不除法）。严格 S/L>R_X 时构造同时对权 1、s、s³、log s 真实场为零、log² 差非零的紧支撑普通密度，再乘 B 得正归一化同律对，真实 E[log s] 差非零。证明先在平滑阶段实际 Mellin 反演得到矩零，再乘多项式保持加权场并消去非目标矩，已审查。与 v217 非例外解析标签三次矩障碍互补：其余幂分母及精确接触仍未由本定理解决，非任意解析标签下界，无有限计数/硬件。

## v221：双窄谱岛连续谱标量信息空间的精确维数

[完整双岛与一般三次系数空间](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CROSS_NARROW_ISLANDS_TWO_INTERVAL_FULL_ROW_AND_CUBIC_SPACE.md) 双复审：已知真实两个完整闭区间，每段各自清孔径、交叉宽度均严格窄。每段可辨识连续标量必须属于 V4=span{1,s,s³,log s}。每段质量、s 和 log 均恢复；若位移区间不交，则8个独立谱行全部识别；若重叠或任一边接触，真实同律差满足 C3_2=ρ C3_1，且实际局部反例实现非零差，故精确可识别空间维数为7，三次系数满足 γ1+ργ2=0。一般有限交叉窄完整谱岛的三次系数空间恰由每个真实位移相交条件 γ_i+ργ_j=0 决定（含同区间）。线性系数的清孔径簇矩阵行空间目前仅充分，秩亏不构成真实同律反例。无孔洞凸包外推、计数或器件。

## v222：解析比值例外族另外两类的三次谱矩歧义已证明

[二次合流 Wronskian 与真实匹配 Green 通量](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_EXCEPTIONAL_V4_POWER_DENOMINATOR_SECOND_CONFLUENCE_CUBIC_ALIAS.md) 双复审。h=A/B，B=b0+b1s+b3s³，A=a0+a1s+a3s³+aL log s，aL≠0。若 b3≠0 或 a3=b3=0，严格清孔径重叠 ρS>L 时仍有完整 T/O/M 律同而 E[s³] 不同的正源。先有唯一七维关系，再用二次合流得到独立行，真实共同裁剪算子和匹配通量保持普通有界谱密度。全带精确接触不作无条件结论，端点条件须显式。剩下仿射非恒定分母并含三次与 log 的混合分子仍待解。非任意解析/随机标签下界，无计数或硬件。

## v223：已经形成集中作者核心主稿与数学附录

**建议首先阅读 [核心主稿](focused_shear/manuscript/AUTHOR_CORE_EXACT_SPECTRAL_INFORMATION_DETERMINISTIC_HIT_LABEL_COUNTS.md) 与 [数学附录](focused_shear/manuscript/AUTHOR_MATHEMATICAL_SUPPLEMENT_EXACT_DETERMINISTIC_LABEL_COUNTS.md)。** 主题为宽带硬环孔径成像的精确信息空间与有限步进确定性 HIT 标签的最少数量。涵盖普通完整律双阈值、实际接触正源反例、确定性 0/1/2 精确分类、简明证明和旧证明依赖、真实科学动机及范围。已完成 [主稿独立数学审阅](focused_shear/manuscript/AUTHOR_CORE_AND_SUPPLEMENT_INDEPENDENT_MATH_READBACK.md) 与 [物理模型审阅](focused_shear/manuscript/AUTHOR_CORE_AND_SUPPLEMENT_INDEPENDENT_PHYSICAL_READBACK.md)，按意见修订文字，未改定理或证明。是作者级草稿，含已审查的精确证明依赖 A1–A8；仍需人类逐项复算证明和完整优先权检索，未声称可直接投稿、不含虚构实验或真实器件验证。

## v224：分谱岛线性矩也出现真实歧义，正长度交叠图下连续信息空间完整分类

[真实正长度位移交叠流与紧支撑 Mellin 线性矩反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CROSS_NARROW_ISLANDS_LINEAR_MOMENT_POSITIVE_OVERLAP_ALIAS.md) 双复审：在有限交叉窄真实闭区间上，令 M_pos 由正长度清孔径位移交叠的连通簇构成，M_closed 包括端点接触。对 m∈ker M_pos 构造真实谱带内部的有符号边流、紧支撑加权原函数与高正阶参考 Mellin 消去，得到每组交叉零场、全局清孔径和零场的正归一化完整律反例，实现分谱岛线性矩差 m。故线性系数 β∈row M_closed 充分识别，β∉row M_pos 确切歧义；两行空间相等时得到连续标量完整分类，连此前五谱岛秩亏实例也有真实反例。仅端点接触的线性矩仍是上下空间夹持，**不是所有接触秩亏都有反例**。保持原有每区间 mass/log 与三次系数精确条件，无硬件或计数。

## v225：核心稿的人类复算指南与最脆弱接触证明的手工复核

在核心稿、数学附录之外，新增 [A1–A8 人类复算顺序](focused_shear/manuscript/AUTHOR_CORE_HUMAN_PROOF_REPRODUCTION_GUIDE.md)、[A1–A3 真实前向模型清单](focused_shear/manuscript/AUTHOR_A1_A2_A3_FORWARD_MODEL_READER_CHECKLIST.md)、[A4 精确交叉接触 log 反例独立手工重推](focused_shear/manuscript/AUTHOR_A4_EXACT_CROSS_CONTACT_INDEPENDENT_HAND_REDERIVATION.md)（PASS）。专门检查没有额外谱宽时普通密度正则性、真实 Mellin 零场和非零谱边际对数差，而不是模拟或旧算术夹具。ρ=1/2,S/L=4 可手算核对二元失败、三色成功。Frieden 1967 [合法全文检索依然 HOLD](focused_shear/manuscript/AUTHOR_PRIMARY_FRIEDEN_1967_LEGAL_ACCESS_HOLD.md)，已核验官方元信息，不绕过限制，不以未找到同类结果推断优先。仍需真实人类证明复现、完整文献审查。

## v226：非恒定仿射分母的混合解析标签在严格双重叠时真实两标量歧义

[16 行 Mellin 紧支撑精确局部化反例](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_V4_AFFINE_NONCONSTANT_DENOMINATOR_MIXED_NUMERATOR_STRICT_BOTH_ALIAS.md) 双复审：固定解析合法 h=A/B，B=b0+b1s、b1≠0，A=a0+a1s+a3s³+aL log s、a3aL≠0。严格 W>max(d,b) 时，真实正源完整 T/O/M 同律而三次、对数谱矩均不同。证明中额外 s、s⁴、s log 权是实际数学加权场非额外读数；确切支撑局部化和非零矩保留已复核。**常数分母且混合分子有额外线性项 a1s 尚需单独证明；旧 v199 仅覆盖无此额外项的仿射 cubic/log。** 精确接触未解决，暂不宣称所有解析标签统一失败。[经典解析 Wronskian 与 ECT 的数学信用](focused_shear/manuscript/SCIENCE_PRIMARY_ANALYTIC_WRONSKIAN_DEPENDENCE_ELIMINATION_SCOPE.md)。

## v227：仅端点接触的线性矩清孔径簇方法限制

[有效 Mellin 端点方程](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CONTACT_ONLY_LINEAR_EFFECTIVE_ENDPOINT_METHOD_LIMIT.md) 双复审**仅作方法限制与必要辅助方程**。有理行清分母后，正长度交叠连通簇的有效分布可以集中到公共端点并互相抵消；p=-1 给出线性矩需求。未经清分母的实际普通密度变换须满足 Riemann–Lebesgue，不能直接代入非零点流。清分母后辅助 delta 导数并非真实入射光子，普通密度也可能通过导数产生辅助分布。故不推论实际接触同律反例或完全恢复，线性空间夹持仍保留。[解析单标签例外族历史范围表](focused_shear/manuscript/AUTHOR_ANALYTIC_SINGLE_TAG_V4_RATIO_FRONTIER_SCOPE_MAP_V222.md) 已标注 v226 后续结果，不把待复审研究当成定理。

## v228：V4 解析比值分母含对数时，精确交叉接触亦存在真实 log 歧义

[双重零点与端点压制构造](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_V4_RATIO_LOG_DENOMINATOR_EXACT_CROSS_CONTACT_LOG_ALIAS.md) 双复审。固定合法 h=A/B，A、B∈V4，B 的 log 系数非零。S/L=R_X 时，14 条基础行加一条真实导数交叉行构成秩15；双重零点保留 log² 差，支付足够端点正则阶数后再施二次乘子，普通 C¹ 密度保持准确闭谱带、无端点原子和额外宽度。实际加权零场与 q/hq=A 正源提升，真实归一化完整类别律相同而 log 差非零。结合 v220 严格重叠，**这类固定标签在交叉接触及以上均失去 log**，非所有解析标签或任意自由设计结论，二分类别可为概率路由而非必须确定性有限步进。

## v229：任意已知紧谱支撑的对数谱矩精确分类与全联合识别

[任意紧谱集、连通分量与残余光谱联合律](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ARBITRARY_COMPACT_SPECTRAL_COMPONENT_LOG_AND_RESIDUAL_JOINT_CLASSIFIER.md) 数学与物理范围双复审。两种候选均在共同已知实际紧谱集 E⊂(0,∞) 上，空间形态可为任意紧支撑联合源。**E[log s] 精确可识别当且仅当 E 的每个真实连通分量 [a,b] 满足 b/a<R_X=u/ℓ**（单点宽度1）。充分性用相对开闭分组的有限窄带细化、真实最低组交叉场重建和剥离、测度连续性。必要性仅当真实连通分量本身是宽完整区间时应用实际反例，非整个凸包。

更强地，满足窄分量条件时，**所有单点连通分量颜色上的完整空间–光谱联合测度均可识别**，包括非孤立单点及奇异连续谱；论证为可数区间分量与真实间隙前缀矩形测度，不作不可数原子求和。因此若共同已知 E 完全不连通，例如紧 Cantor 型谱集，完整普通律唯一识别整个联合源（理想精确律，不代表有限剂量超分辨）。另在 C_*=非退化区间并集闭包且 C_*∩C_*/ρ=∅ 时有连续标量完整分类：每个区间上 V4，单点分量残余上任意满足全局连续性的目标。闭包接触和更大未知竞争支撑尚未决定。

## v230：常数分母含额外线性项的解析混合标签也在严格双重叠失效

[三项真实混合权的双中心 Mellin 消去](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CONSTANT_DENOMINATOR_LINEAR_CUBIC_LOG_STRICT_BOTH_ALIAS.md) 双复审。固定合法 h=a0+a1s+a3s³+aLlog s（a3、aL 非零），严格 W>max(d,b) 时存在真实完整 T/O/M 同律正源对，两目标 E[s³]、E[log s] 均不同。额外线性项用真实 s 加权场处理而非以已知线性标量替代；p=0 与 −2 的精确两中心消去、16 行紧支撑局部化保证实际谱带内正源。至此该常数分母子类补齐，**全部解析标签的严格区域统一分类须另行逐案审查，接触等号及任意非解析仍未决定。** 无硬件/有限计数或协方差。

## v231：全部解析型谱标签的严格区间精确最小数

[解析单标签穷尽分类](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_ANALYTIC_HIT_LABEL_EXACT_MINIMUM_STRICT_CASE_COVER.md) 数学与物理独立复审通过。已知硬环、未知单位联合源、理想同核完整类别场：W<min(d,b) 时零个附加标签；min≤W<max 时恰好一个；W>max 时恰好两个。W=max 的等号仍只有 1–2 下界/上界。解析 h 在连通带内部的八函数独立情形或 V4 的 Bh=A 比值逐类均存在实际正源同律反例，严格内缩谱段避免任意端点值问题，无需除以 B 的零点。与 v215 非解析确定性有限阶梯分类不同，不能推广至任意可测标签。另有 [断开紧谱支撑一手文献范围](focused_shear/manuscript/SCIENCE_PRIMARY_TOTALLY_DISCONNECTED_SPECTRAL_JOINT_UNIQUENESS_SCOPE.md)。纯谱标量，非硬件/有限剂量或剪切结论，优先权仍待核查。

## v232：可数个仅闭包接触点不损害纯谱信息

[紧谱连续标量精确分类扩展](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_COUNTABLE_CLOSURE_CONTACT_COMPACT_SPECTRAL_FULL_SCALAR_CLASSIFIER.md) 双复审。所有实际非退化区间均交叉窄且实际清位移不相交；即使闭包互相交于可数多点，逐区间 V4={1,s,s³,log s} 仍精确可识别，单点连通分量残余可任意连续。证明区分真实有符号谱质量和支撑闭包；混合阈值连通分量必含不可数完美集。Cantor 构造只是间隙剥离证明方法的限制，不是实际光学同律反例。未推及有限剂量、硬件或普适必要性。

## v233：解析非例外掩模在精确清接触的子类边界突破

[高阶选择性端点 Euler 行](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_EXACT_CLEAR_CONTACT_HIGHER_ENDPOINT_JETS.md) 双复审。W=d 精确接触、掩模在闭带的邻域解析且非 V4 比值例外，原连续前八阶 Wronskian 即使两端为零，也存在实际正源完整类别同律而纯三次谱矩不同。不能推广至仅开区间解析、例外比值或全类别最大等号。另见 [解析和确定性阶梯标签的对比论文导言](focused_shear/manuscript/AUTHOR_ANALYTIC_VS_FINITE_STEP_LABEL_MINIMUM_COMPANION.md)：两种数学设计类不可相互包含，最少标签可双向相差一。无实验/硬件/有限噪声结论。

## v234：Cantor 型完美累积的受限正则性结果与一手对比

[有限径向普通系数、所有接口点平均平坦的受限纯谱定理](focused_shear/manuscript/SCIENCE_HARD_ANNULUS_CANTOR_MEAN_FLAT_FINITE_RADIAL_RESTRICTED_CUBIC_RECOVERY.md) 双复审。真实同一宽带成像律推导两个中间清场分别为零，逐区间纯三次矩与其他 V4 标量可识别；接口条件是额外先验，连续系数足够，普通 L1 及任意空间形态尚未解决。不是任意完美累积谱集全分类，也没有一般反例。[Finlayson–Zhu 等一手对比](focused_shear/manuscript/SCIENCE_PRIMARY_GRADED_VS_DETERMINISTIC_SPECTRAL_TAGS_EXACT_LABEL_SCOPE.md) 区别直接谱通道积分的经典行空间必要性与真实完整色差场的设计类别最小数；优先权仍待核查。

## v235：解析与确定性阶梯谱标签独立完整对比作者稿

[修改后完整作者稿](focused_shear/manuscript/AUTHOR_COMPANION_ANALYTIC_AND_FINITE_STEP_EXACT_SPECTRAL_HIT_LABEL_MINIMA.md)，[数学表述复审](focused_shear/manuscript/AUTHOR_COMPANION_FULL_INDEPENDENT_MATH_EDITORIAL_READBACK.md)，[物理范围复审](focused_shear/manuscript/AUTHOR_COMPANION_FULL_INDEPENDENT_PHYSICAL_EDITORIAL_READBACK.md) 均通过。已纳入文字澄清、确切证明引用及 [一手文献表](focused_shear/manuscript/AUTHOR_COMPANION_PRIMARY_CITATION_REFERENCE_TABLE.md)，未改动证明或阈值。另附 [读者核对表](focused_shear/manuscript/AUTHOR_COMPANION_HUMAN_READER_CLAIMS_CHECKLIST.md)、[物理模型核对表](focused_shear/manuscript/AUTHOR_COMPANION_PHYSICAL_FORWARD_MODEL_READER_CHECKLIST.md)、[审稿 FAQ](focused_shear/manuscript/AUTHOR_COMPANION_REVIEWER_FAQ.md) 与 [紧谱证明导航](focused_shear/manuscript/AUTHOR_COMPACT_SPECTRAL_SUPPORT_HUMAN_PROOF_NAVIGATION.md)。v223 主稿不覆盖；人类复算和优先权仍需完成，非投稿保证。解析最大等号仍未解决，任意可测标签仅部分最小数。

## v236：人类作者复核、投稿合规与科研叙事规划

[两本期刊官方投稿政策核查](focused_shear/manuscript/AUTHOR_OFFICIAL_OPTICA_NATURE_PHOTONICS_POLICY_AND_REPRODUCIBILITY_GATE.md)、[人工复核风险及验收清单](focused_shear/manuscript/AUTHOR_HUMAN_REVIEW_RISK_REGISTER_AND_SUBMISSION_GATES.md)、[论文结构建议](focused_shear/manuscript/AUTHOR_PUBLICATION_ARTICLE_ARCHITECTURE_AND_REVIEW_GATES.md)、[审稿人质疑及科研动机](focused_shear/manuscript/AUTHOR_SKEPTICAL_REVIEWER_SCIENTIFIC_FRAMING_GATE.md)、[物理术语表](focused_shear/manuscript/AUTHOR_COMPANION_PHYSICAL_GLOSSARY.md)、[已知紧谱先验与全带标签区分](focused_shear/manuscript/AUTHOR_COMPACT_SUPPORT_VS_CONNECTED_BAND_LABEL_INTERPRETATION.md)。建议一篇整合论文，先解释 v178 普通宽带纯谱连续信息完整分类，再比较两个不可互含标签设计类的极限。**Optica 官方禁止 AI 生成投稿稿件文本。当前作者准备稿只能作为科研辅助材料；必须由人类作者独立复算、原创撰写、复核当时政策、如实披露适用的 AI 使用。** Nature Photonics 具体 AI 政策、完整优先权与人工复现均待明确。未投稿、无新证明或实验成果。

## v237：人工复核验收清单与合法全文文献待取

[人工复算签核表](focused_shear/manuscript/AUTHOR_HUMAN_LED_REPRODUCIBILITY_SIGNOFF_CHECKLIST.md)、[作者决策与投稿暂停条件](focused_shear/manuscript/AUTHOR_HUMAN_AUTHOR_DECISION_TREE_SUBMISSION_HOLD.md)、[模型假设与真实仪器资料区别](focused_shear/manuscript/AUTHOR_MODEL_ASSUMPTION_VS_INSTRUMENT_DOCUMENTATION.md)、[措辞修正](focused_shear/manuscript/AUTHOR_POLICY_ARCHITECTURE_RESIDUAL_COPY_CORRECTIONS.md)、[Frieden 与 O’Neill 合法文献取阅清单](focused_shear/manuscript/AUTHOR_PRIMARY_FRIEDEN_ONEILL_LEGAL_ACCESS_HOLD_LIBRARY_REQUESTS.md)。两篇全文仍受限，列出授权图书馆可请求的确切引文；未越权访问、联系或购买。清单是待人类执行的验收过程，并非人工证明已完成。再次明确未完成优先权核查、作者独立原创及期刊合规，不是投稿稿件。无新增定理或实验。

## v238：实际天文对数谱加权的一手背景与人工复核重点

[Thompson 1986、Bessell–Murphy 2012 一手天文文献](focused_shear/manuscript/AUTHOR_PRIMARY_ASTRONOMICAL_LOG_WEIGHTED_EFFECTIVE_WAVELENGTH_SCOPE.md)：已有几何有效波长/频率的光子及响应加权对数均值定义，给本研究对数目标以真实学术背景，但它属于响应加权，不等同于纯入射 E[log s]，亦无三次矩常规天文用途证据。[天文宽带色与入射／检测区别](focused_shear/manuscript/AUTHOR_PRIMARY_ASTRONOMICAL_BROADBAND_COLOR_SOURCE_VS_DETECTED_CONTEXT.md)、[Hadamard/Tikhonov 反问题历史背景](focused_shear/manuscript/AUTHOR_INVERSE_PROBLEM_IDENTIFIABILITY_VS_STABILITY_CLASSICAL_CONTEXT.md)。[三项关键人工验收工作](focused_shear/manuscript/AUTHOR_TOP_THREE_HUMAN_READINESS_WORK_ITEMS.md)：独立复算、合法一手文献取阅与优先权对比、人工原创与最终证明签核。无新定理或实际光学性能主张；未投稿。

## v239：2026 年 Nature Photonics 同领域一手文献对比

[Chang、Adamo 与 Zheludev 的文献对比](focused_shear/manuscript/AUTHOR_PRIMARY_CHANG_ADAMO_ZHELUDEV_2026_INFORMATION_SCOPE.md)：区别可恢复但难估计的信息与本研究理想观测下的精确目标不可辨识性。两者模型、目标及光子预算定义均不同，不能直接比较。仅供人工科研复核及文献归功，不是新定理或投稿材料；历史全文与人工证明仍待核查。

## v240：两篇历史全文已收到并核查

[Frieden 1967 与 O’Neill 1956 勘误直接阅读记录](focused_shear/manuscript/AUTHOR_PRIMARY_FRIEDEN_ONEILL_SUPPLIED_PAGE_READBACK.md)。Frieden 全文七页完备；O’Neill 勘误确实位于共享印刷第 1096 页。历史宽谱恢复所用的频率相关互谱相干与本研究的普通宽带积分观测不同；勘误指出原公式 26 的中间区间表达式漏项。两篇全文访问障碍解除，不代表优先权确认、人工证明验收或新的定理。原始 PDF 私下保留，不进入项目归档或公开仓库。

## v241 — renewed research: current prior art and visible proof-review provenance

[Author evidence note](focused_shear/manuscript/AUTHOR_20261226_RESEARCH_PRIORITY_AND_O1_REVIEW_STATUS.md): three contemporary mathematical mixture precedents, recent Euclid collaboration research and published scientific counterpoint, plus visible reconciliation of the frozen v178 review status against six actual agent receipts. No new theorem or instrument validation. Human O1–O3 independent verdict and scope-specific priority comparison remain the meaningful next gates.

## v242 — bounded scholarly evidence: abstract identification and real spectral targets

[Author evidence note](focused_shear/manuscript/AUTHOR_20261226_FUNCTIONAL_AND_OUTCOME_PRIOR_ART.md): grouped older band-limited finite mixtures, abstract functional-identification/normalized outcome-count precedents, and measured astrophysical spectral-weighting examples. The generic concepts are known; direct transfer to the specified calibrated model, exact cubic/log scientific application, and priority remain unestablished. No new optical theorem or empirical result. Focus on independently human-reproduced O1–O3 proof and specific scoped priority assessment.

## v243 — O1–O3 independent cold-reader navigation

[Bounded 35-leaf cold-reader crosswalk](focused_shear/manuscript/AUTHOR_20261226_COLD_READER_O1_O3_NESTED_NAVIGATION.md) resolves ten additional legacy file names (15 total with v241), records source-pin/title evidence, and distinguishes essential versus background. All linked staged files exist in the preserved archive. No new proof, historical byte identity, or human verdict. Human O1–O3 verification remains the next gate.

## v244 — diversity precedent and cubic spectral scientific relevance

[Author literature comparison](focused_shear/manuscript/AUTHOR_20261227_DIVERSITY_PRECEDENTS_AND_SPECTRAL_VALUE.md): historical broadband diversity uniqueness/conditioning question, separability-based predecessors, direct conditional relevance of a cubic photon spectral statistic in published fluorescence work, and mathematical/observational claim boundaries. Literature-only advance. No new optical theorem, independent human verdict, priority clearance, or practical validation.

## v245 — contemporary diversity precedent and source audit

[Research-preparation literature evidence](focused_shear/manuscript/AUTHOR_20261227_CONTEMPORARY_DIVERSITY_AND_SOURCE_AUDIT.md) records a directly inspected 2024 gray-world assumption, the accessible Cramér–Wold author preprint, scope corrections for projection and model-discrepancy literature, and scientific negative controls. The 1962 original full text, independent human O1–O3 verdict, and priority remain open. No new theorem or simulation.

## v246 — scientific uses of cubic and logarithmic spectrum statistics

[Scientific-context evidence note](focused_shear/manuscript/AUTHOR_20261227_SPECTRAL_STATISTICS_SCIENTIFIC_APPLICATIONS.md) records published examples of a passband-weighted geometric effective wavelength (2012) and a transition-specific cubic fluorescence spectral statistic used in radiative-lifetime estimation (2017), alongside independent scientific context and negative controls. These are not unweighted incident-moment applications or proof of shear calibration. No new theorem or simulation; independent human review remains open.

## v247 — historical spectral definition and observed spatial mixing

[Historical source and observed-data comparison](focused_shear/manuscript/AUTHOR_20261227_HISTORICAL_SPECTRAL_AND_OBSERVED_MIXING_SCOPE.md) records the 1982 original-author log-wavelength precedent, response conventions, model-based mass comparison, and observed SPIDER and NGC 604 spectral complexity with explicit inference boundaries. No new theorem or simulation. Human proof and scoped priority review remain open.
