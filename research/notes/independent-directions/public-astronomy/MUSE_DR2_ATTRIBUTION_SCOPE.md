# MUSE DR2 目录的出处与公开数据声明

2026-12-28。仅核查现有 [MUSE_DR2_863_8538.tsv](MUSE_DR2_863_8538.tsv) 和 [目录身份记录](MUSE_DR2_IDENTITY_SCOPE.md) 的官方归属与引用范围，无数据复算或软件验证。

- [ESO 2023-04-11 Phase 3 DR2 专属发布说明](https://www.eso.org/rm/api/v1/public/releaseDescriptions/208)，第 1 页 Important Note、第 3 页 Catalog：源目录公开于 CDS J/A+A/670/A4；ESO 主目录来源于同一 CDS 目录，其属性范围较有限。档案服务间存在直接来源关系，不意味着不同返回文件字节相同。
- 同一说明第 4 页 Acknowledgements：使用此数据（亦含第三方服务取得）需引用 Bacon et al., A&A 670, A4 (2023)，[论文 DOI](https://doi.org/10.1051/0004-6361/202244187)。经 ESO 下载的处理数据需注明 ESO Science Archive Facility 及 [数据 DOI](https://doi.org/10.18727/archive/85)；如存在档案请求号，还需注明该号码。
- [ESO 数据访问政策](https://archive.eso.org/cms/eso-data-access-policy.html)（2022-11-07），第三方分发节：档案原始及处理数据分发使用 CC BY 4.0 条款，需标明 ESO 来源并保留文件头。该政策亦将科学使用致谢要求适用于第三方服务。
- [ESO DOI 元信息](https://doi.eso.org/10.18727/archive/85) 的描述与 Rights 字段：此为持续增长的数据集，其 DOI 指向当前最新数据；不能凭 DOI 确定下载文件的逐字节版本。
- 已存 TSV 属 CDS VizieR 对两条目录记录的原始返回，而非 ESO 原始 FITS。返回元数据保留 CDS 目录 DOI [10.26093/cds/vizier.36700004](https://doi.org/10.26093/cds/vizier.36700004)、来源、镜像、检索时间及 rights_uri；相关字节校验已见身份记录。该 rights_uri 的现行完整条款尚未取得，故 CDS 自制元数据许可范围列 HOLD，不将 ESO 数据许可外推至 CDS 自有内容、其他数据或本地研究软件。

这份出处说明不改动任何观测表，不是法律合规判定，也不能支持新的科学发现或工程部署主张。数据来源、数据授权与软件授权须分别解释。
