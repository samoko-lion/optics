# 独立研究方向：初筛与推进计划

2026-12-28，依据现有 [六条工作线结果及边界](../../early-projects/2026-12-21/RESULTS.md) 进行成文价值初筛。本目录与协作者正在打磨的光谱信息极限、本征形状可辨识性、测量标签复杂度三篇分开；不改变其论文或审查状态。以下是文献比较及研究决策，不是新定理、实验报告或投稿稿件。

## P0：光计算的任务级能耗证据

**问题。** 哪些已发表的光子与电子推理性能比较具有可复核的共同任务、质量及能耗边界？哪些只是器件指标、模型或投影？不预设任何技术胜出。

- Chen 等，[*All-analog photoelectronic chip for high-speed vision tasks*, Nature 623（2023）](https://doi.org/10.1038/s41586-023-06558-8)，Fig. 6d,e 与 Methods，已报告三类 ImageNet 串行推理、相同测试准确率的实测比较。此为对“没有同任务、同质量比较”的直接反例；不同网络可以构成任务级对照，但不能把其分项能耗直接视为两台完整服务节点的统一墙插测量。
- Zhong 等，[*Lightning*, SIGCOMM 2023](https://people.csail.mit.edu/ghobadi/papers/lightning_sigcomm_2023.pdf)，§6 Fig.16 的原型准确率及 §8 Table 3 的能耗投影属于不同证据等级；§9 为规模模拟。不能将后者当作前者原型的实测推理能耗。
- Ahmed 等，[*Universal photonic artificial intelligence acceleration*, Nature 640（2025）](https://doi.org/10.1038/s41586-025-08854-x)，Fig.4、Table 1 与[公开材料](https://github.com/lightmatter-ai/upaia-paper-2025)提供任务质量及处理器指标的另一类证据；不等同于相同任务质量和运行场景下的配对整机能耗。
- Tschand 等，[*MLPerf Power*, HPCA 2025](https://arxiv.org/pdf/2410.12032)，及[公开测量规范（Inference v2.0，2022）](https://github.com/mlcommons/inference_policies/blob/master/power_measurement.adoc)已建立系统级比较与可重复性规则。新稿不应把这些规则包装为新发明。

**首轮产出：** [单项性能主张证据表与新颖性核查](optical-computing/CLAIM_EVIDENCE_PILOT.md)。目前已有强直接先例，最接近的 Nature Photonics 补表未核，成文新颖性暂列 HOLD。另核查 [既有计算成本与准确度理论](optical-computing/THERMODYNAMIC_PRIOR_SCOPE.md)，其通用资源—精度界已有直接原始研究，泛化极限主题为 NO-GO。

**下一步及验收。** 先开展范围明确、可重复的公开文献证据集，以单条性能主张为记录单位，不混用互不相同的任务或证据。每项注明原文图表、任务和质量对照、输入边界、能耗口径、实测/模型/投影、可比较条件，以及缺项。纳排标准先列出，并同时保留支持光计算优势与不支持的证据；若不同读者不能从同一出处得到一致分类，则列为未决。只有当证据覆盖足够、对读者产生独立新认识时才评估成文；不将文献审计视为理论复杂度下界或硬件性能创新。

## P1：公开光子学数值保证的证据边界

现有 PRISM 五层案例是特定离散谱点和扰动范围上的既有数值结果，不是连续全带或实物容差结论。十个公开硅光采样点与跨求解器比对属于观察证据，不等同于证明。

- Willey，[*Design of Optical Coatings Taking Consideration of Probable Production Errors*, SVC Proceedings 2000, pp.230–233](https://www.svc.org/clientuploads/directory/resource_library/00_230.pdf)，Procedures 含端点组合评估；这不同于对连续扰动区域的完整最坏情形证明。
- Azunre 等，[*Guaranteed global optimization of thin-film optical systems*, NJP 21, 073050（2019）](https://doi.org/10.1088/1367-2630/ab2e19)，§3.2.1、Appendix A.2，已有严格的目标函数区间界与离散宽带示例；参数域优化证书不等同于所有连续波长的性能保证。
- Botten 等，[*The finitely conducting lamellar diffraction grating*, Optica Acta 28（1981）](https://doi.org/10.1080/713820680)，[§2.7 p.1095](https://mcgrating.com/references/ref06.pdf#page=9)明确指出其无损模态形式的总能量平衡不能判别截断误差。Granet，JOSA A 15（1998），[p.1128](https://mcgrating.com/references/ref20.pdf#page=8)亦区别能量平衡与计算精度。故既有棋盘格例不能作为这一原理的首创。
- Civiletti、Lakhtakia、Monk（2021），[作者版 §§6、8](https://arxiv.org/pdf/2001.09866)，已有受限问题类的收敛理论；不直接等同于任意三维器件特定性能的证书。

**判断。** 保留现有基准为限定范围的证据案例，结合既有出版研究梳理不同“保证”的目标、参数域、波段范围、证据等级；尚不足以形成新的通用逆向设计结论。不新增器件、设计、计算或测试。

**后续核查：** [科研证据范围与既有发表规范](numerical-evidence/PUBLICATION_EVIDENCE_SCOPE.md)。已有更直接学科复现等级和 44 项研究的系统分类先例，故宽泛新颖性判为 NO-GO；可用于项目内部科研质量，狭义元研究保持 HOLD。

## P2：公开天文档案中的跨目录解释边界

[既有 MUSE/XDF 结果](../../early-projects/2026-12-21/RESULTS.md#3-最新公共数据)只报告 UDF3492 的积分孔径观测差异。

- Straughn 等，[PEARS HUDF 研究（2008），Fig.4、Table 1 与多结点讨论](https://arxiv.org/pdf/0802.2912)，已经明确研究同一复合体的多个发射结点，以及红移未定的疑似叠加源。原表的低分辨率 [O III] 特征与当前档案中的分线孔径结果不具有相同的定义或采集条件，不能据此声称物理趋势反转或独立复现了同方向差异。原表 75753-3 和 75753-1 的名义等效宽度排序与仓库报告的北/西南比例方向不同；仓库比例范围来自提取条件变化，不是置信区间。更不应把空间发射差异包装为首次发现。
- Martínez-García 等，[*Colour jumps across the spiral arms of Hubble Ultra Deep Field galaxies*, MNRAS 524（2023）](https://doi.org/10.1093/mnras/stad1805)，Table 2 明列 UDF3492 / UVUDF51705 及红移，Fig.4 与 Table 6 是不同的科学目标，不是既有的双孔径线等效宽度分析。

**判断。** 先保留为有明确出处的档案复现/解释范围案例。目前不能支持独立新天体发现，也不外推到巡天形状或校准。[ESO MUSE DR2 官方目录](https://www.eso.org/qi/catalog/show/409) 的两条原始目录行现已通过 CDS 正式目录 Harvard 镜像取得，见 [DR2 身份复核与原始返回](public-astronomy/MUSE_DR2_IDENTITY_SCOPE.md)。863 的 RAF-ID 51705 与 UDF3492 文献别名一致；8538 为另一红移的登记源，具体 PEARS 结点身份及原局部孔径结果仍未独立复核。

**另行初筛：** [三个公开天文科学问题及直接先例](public-astronomy/SCIENCE_QUESTION_TRIAGE.md)。矮星系停止形成恒星、局部星团破坏、极富锂红巨星均为真实科学问题，但相关直接研究已很丰富，公开目录及因果证据尚不足以独立成文；更偏天文学，保持 HOLD。最强星团候选的[公开资料门槛](public-astronomy/PHANGS_DATA_AVAILABILITY.md)已核：当前官方 MUSE 产品未核到完整逐区时间分辨形成史，既有十波段年龄与 HST 部分共享，团队已预告独立形成史工作。

**长期未决的星际吸收谱候选：** [DIB 载体证据与公共目录门槛](public-astronomy/INTERSTELLAR_BAND_SCOPE.md)。已确认 C₆₀⁺ 强带实验正对照、弱带归属的不同观测证据及直接相关性先例；公共目录不构成独立分子身份参照，暂 HOLD。

## P3：光子生成模型的科学范围

最初选题中的 2026 年报道已核实，[原始出处与主张边界](generative-optics/PHOTONIC_FLOW_MATCHING_SCOPE.md)。约千倍为特定比较的采样数量，不是整机实测提速；约十倍为 FID 比较。既有 Nature 2025 快照生成、ICML 2025 流匹配误差分析，故宽泛主张 NO-GO，独立科学贡献 HOLD。

## 继续工作的边界

P0 已完成证据试点，新颖性 HOLD；P1 宽泛证据分级已知先例，内部质量规范 GO、独立理论 NO-GO；P2 的独立公共数据问题也已初筛为 HOLD；P3 已核初始选题出处与在先范围，具体新科学问题尚 HOLD。下一步仅在能提出与现有研究实质不同的高价值科学问题时继续，不为了延续工作而重复文献列表。每个阶段保存原文定位、正反对照、未决问题与清晰的否定结果。三条线的成文潜力须重新根据证据判断；理论创新、独立复核和实际投稿分别验收。新材料直接放入相应普通研究目录，不覆盖协作者内容或新增历史备份。

## P4：民用生物显微图像档案（初筛，未立项）

[Williams et al., Nature Methods 14 (2017), DOI 10.1038/nmeth.4326](https://doi.org/10.1038/nmeth.4326)，[作者稿 Fig.2](https://www.biorxiv.org/content/10.1101/089359v2.full.pdf#page=12)，已有基于三项公开显微研究标注的跨研究科学比较；这是资源作者展示再利用，不是外部独立团队从同一版本原始图像复现的证明。[REMBI 元数据建议，Nature Methods (2021)](https://doi.org/10.1038/s41592-021-01166-8) 与 [BioImage Archive 资源论文，JMB (2022)](https://doi.org/10.1016/j.jmb.2022.167505) 已建立明确在先的共享与复用范围。[档案政策 v1.2](https://www.ebi.ac.uk/bioimage-archive/help-policies/)（2026-09-17），Dataset submission, updates and persistence 第 6 条，说明修订不改变 accession；同一编号不直接建立同版本字节身份。此结论与已有天文档案出处审查相似，不是新光学规律。此次未核实同时具有独立团队、同一原始图像版本与新科学结果的案例；不足以独立成文，不启动技术项目。

## 2026-12-29 工程可用性证据索引与立项状态

以下汇总既有记录，不代表新科研突破或可部署算法。独立方向取舍以具体新科学贡献及相应验证证据为门槛，而不是资料数量。

| 方向 | 已完成的补充证据 | 当前判断 |
| --- | --- | --- |
| P0 光计算 | [主张证据表及三轮 MLPerf 名单](optical-computing/CLAIM_EVIDENCE_PILOT.md)：有限的直接列名核查不是性能评价 | HOLD；未建立独立新贡献 |
| P1 数值证据 | [发表证据范围](numerical-evidence/PUBLICATION_EVIDENCE_SCOPE.md)：宽泛证据分级已有直接先例 | 内部用途 GO；泛化理论 NO-GO，狭义元研究 HOLD |
| P2 公共天文 | [MUSE/XDF 出处与发行版本](public-astronomy/MUSE_DR2_ATTRIBUTION_SCOPE.md)、[科研软件发行及实际采用参照](public-astronomy/SOFTWARE_ARTIFACT_EVIDENCE.md)：出处与复现、软件发布、实际采用各自独立 | 既有档案有部分可核出处；新科学发现、独立复现及工程部署均未建立；HOLD |
| P3 光子生成 | [文献与公开产物范围](generative-optics/PHOTONIC_FLOW_MATCHING_SCOPE.md)：数据合理请求声明与归档软件先例，未确认独立复现 | 宽泛主张 NO-GO；具体新贡献 HOLD |
| P4 生物显微档案 | 上节已有共享与复用先例及版本身份限制 | 不立项 |

目录证据核查可提高已有成果的出处清晰度和审阅便利，但不能替代研究创新、独立复核或工程验收；不将协作者的三篇 R4 算作这批独立方向的成果。
