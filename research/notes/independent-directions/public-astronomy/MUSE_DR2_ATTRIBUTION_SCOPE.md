# MUSE DR2 目录的出处与公开数据声明

2026-12-28。仅核查现有 [MUSE_DR2_863_8538.tsv](MUSE_DR2_863_8538.tsv) 和 [目录身份记录](MUSE_DR2_IDENTITY_SCOPE.md) 的官方归属与引用范围，无数据复算或软件验证。

- [ESO 2023-04-11 Phase 3 DR2 专属发布说明](https://www.eso.org/rm/api/v1/public/releaseDescriptions/208)，第 1 页 Important Note、第 3 页 Catalog：源目录公开于 CDS J/A+A/670/A4；ESO 主目录来源于同一 CDS 目录，其属性范围较有限。档案服务间存在直接来源关系，不意味着不同返回文件字节相同。
- 同一说明第 4 页 Acknowledgements：使用此数据（亦含第三方服务取得）需引用 Bacon et al., A&A 670, A4 (2023)，[论文 DOI](https://doi.org/10.1051/0004-6361/202244187)。经 ESO 下载的处理数据需注明 ESO Science Archive Facility 及 [数据 DOI](https://doi.org/10.18727/archive/85)；如存在档案请求号，还需注明该号码。
- [ESO 数据访问政策](https://archive.eso.org/cms/eso-data-access-policy.html)（2022-11-07），第三方分发节：档案原始及处理数据分发使用 CC BY 4.0 条款，需标明 ESO 来源并保留文件头。该政策亦将科学使用致谢要求适用于第三方服务。
- [ESO DOI 元信息](https://doi.eso.org/10.18727/archive/85) 的描述与 Rights 字段：此为持续增长的数据集，其 DOI 指向当前最新数据；不能凭 DOI 确定下载文件的逐字节版本。
- 已存 TSV 属 CDS VizieR 对两条目录记录的原始返回，而非 ESO 原始 FITS。返回元数据保留 CDS 目录 DOI [10.26093/cds/vizier.36700004](https://doi.org/10.26093/cds/vizier.36700004)、来源、镜像、检索时间及 rights_uri；相关字节校验已见身份记录。该 rights_uri 的现行完整条款尚未取得，故 CDS 自制元数据许可范围列 HOLD，不将 ESO 数据许可外推至 CDS 自有内容、其他数据或本地研究软件。

这份出处说明不改动任何观测表，不是法律合规判定，也不能支持新的科学发现或工程部署主张。数据来源、数据授权与软件授权须分别解释。

## 旧档案实际成员范围（目录元数据核查）

固定于 R4 之后的 83bfac8e 版本，仅查旧目录列表与历史说明。

- `research/early-projects/2026-12-21/data/MUSE-XDF/` 实际列有 6 个公开裁剪文件，总 4,187,520 字节，包括 2 个 MUSE 和 4 个 XDF 裁剪；非完整上游观测产品。
- `research/early-projects/2026-12-21/repro/MUSE-XDF/` 实际列有 9 个成员：历史说明、4 条头部记录、2 份文本结果、2 份归档程序。只核对成员存在性，未读取或执行程序、未验证结果。
- 外层 README、REPRODUCE、SHA256SUMS、RESULTS 均在现有普通研究目录。完整上游产品见 [ESO](https://doi.org/10.18727/archive/85) 及 [STScI XDF](https://archive.stsci.edu/prepds/xdf/)，不应把小裁剪当作原观测全集。历史 README 亦明确包不包含全部更早原件。
- 2026-12-28 补存的 CDS 两行 TSV、身份记录和本文是后来取得的出处材料，不冒充旧分析的原始证据。

本次目录核查不构成校验清单重算、独立复现或任意完整性担保。原历史缺失记录不变。

## CDS 权属区分的历史佐证（2026-12-28 补查）

[CDS 提交的 CoreTrustSeal 申请文档](https://www.coretrustseal.org/wp-content/uploads/2019/02/Strasbourg-Astronomical-Data-Centre.pdf#page=9)（2019-02-05 认证版本，§II Licenses, R2 Response，PDF 第 9 页）自述其增添的元数据和增值内容由 CDS 持有并开放使用、保留数据生产者的原许可；部分科研机构来源的许可列于数据 ReadMe。该历史表述没有为 CDS 增值内容指定 CC BY 许可，早于 MUSE DR2 发布，也不适用于本地软件。此次仍未获得当前目录 rights_uri 的完整条款及 DOI 注册记录中的可判读权利声明；具体再分发范围继续 HOLD。未取得声明不表示不存在声明。本记录仅说明官方历史权属区分，不是现行许可确认或法律合规结论。

## XDF 上游发行身份补查（2026-12-29）

[MAST HLSP 总目录](https://mast.stsci.edu/hlsp/) 的 Hubble eXtreme Deep Field 项给出合集 DOI [10.17909/T9RG6J](https://doi.org/10.17909/T9RG6J)，登记发布日期为 2013-04-05；[官方 XDF Data Release 1.0](https://archive.stsci.edu/prepds/xdf/) 的 Citation 节列出 Illingworth et al., ApJS 209, 6 (2013)，[论文 DOI](https://doi.org/10.1088/0067-0049/209/1/6)。同一发布页 Data Products / Nomenclature 及 Data 的 ACS/WFC 60 mas 表中，四个 F606W、F814W 的 `sci`/`wht` 基名与旧目录文件名去掉本地 `.head` / `.cut.fits` 后对应，版本标记为 `v1`（1.0）。

[MAST DOI 指引](https://archive.stsci.edu/publishing/doi) Step 1(b) 及 FAQ 说明 HLSP DOI 对应整个集合，文件版本须另行注明。上述为官方名称和版本身份的对应证据，未检查或下载原始 FITS、未检查本地头部或裁剪像素，不能证明逐字节来源链、裁剪方法、历史科学结果正确性或软件复现。
