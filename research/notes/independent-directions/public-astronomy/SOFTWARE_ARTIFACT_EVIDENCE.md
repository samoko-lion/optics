# 公共天文研究软件：发布身份与证据范围

2026-12-28，独立方向工程可用性材料核查。此记录是学术发布与出处证据比较，不是新算法、数值实验、软件认证或投稿稿件；不评价协作者负责的三篇 Optica R4。

## 现有规范（原始出处）

- [AAS 软件政策](https://journals.aas.org/policy-statement-on-software/)，Guidelines for software articles / citation / Review of Software：期刊建议合适的开源许可和特定版本归档 DOI，但明确访问方式即可符合该项要求；软件论文与具体版本引用各自有作用。AAS 不要求本刊审稿人直接评审软件，故论文发表不能自动作为软件独立审核证据。
- [JOSS 投稿要求与预审门槛](https://joss.readthedocs.io/en/latest/submitting.html#pre-review-screening-criteria)：当前要求超过六个月的公开活跃开发历史、实际科研使用、开放协作实践和持续迭代；作者自身科研使用是最低事实门槛，外部参与为强正面信号。单次分析或集中上传不等同于独立软件贡献。同行软件审核与具体工程场景适用性仍是不同问题。
- [FAIR4RS v1.0（2022）](https://doi.org/10.15497/RDA00068)，[原始规范 Table 1](https://www.rd-alliance.org/wp-content/uploads/2022/03/FAIR4RS20principles20v1.020final.pdf#page=5)：F1/F1.2 涉及软件及各版本标识，A2 涉及资源下线后元数据可得性，R1.1/R1.2 涉及授权及出处。可发现、访问和引用不是技术正确性或生产环境适用性的证明。

## 一个公开档案查询软件参照

Astroquery 是天文档案查询软件，不是成像重建方法，亦非本项目实际依赖的证据。[软件论文](https://doi.org/10.3847/1538-3881/aafc33) 和 [v0.4.7 发布页](https://pypi.org/project/astroquery/0.4.7/) 分别提供学术来源与具体发布身份；发布页说明每个版本有单独的 Zenodo DOI。[官方文档](https://docs.astropy.org/projects/astroquery/en/stable/index.html) 独立陈列用户资料。软件、版本和上游观测数据的引用不能互相替代。

## 对现有 MUSE/XDF 档案的适用范围

[既有 DR2 身份复核](MUSE_DR2_IDENTITY_SCOPE.md) 已保存正式文献、ESO 数据发布 DOI、CDS 目录 DOI、原始目录行及精确下载、时间和校验凭据。因此这份目录记录有可核查的输入来源；不能据此证明此前局部分析已独立复现。

该记录与早期成果汇总中没有核实到独立可复用软件的专门发布标识、独立软件授权、面向新用户的完整资料或者异组复现证据。这只限定已查阅文档，不断言全仓库相应材料不存在。上游数据 DOI 不等于本地软件 DOI。生产适用性、外部采用和维护承诺也各需独立证据，不能由仓库公开、学术引用或数据出处推得。

**结论：** 现有档案的来源可追溯性有实证；研究软件独立发布、外部复现及工程适用性未据此建立。此项为材料范围评估，不是技术改进方案或新科研结果。

## 外部科研实际使用的正对照：MPDAF

MPDAF 是 CRAL 维护的公共天文数据研究软件。[Piqueras et al., ASP Conf. Ser. 521 (2019), p.545](https://aspbooks.org/a/volumes/article_details?paper_id=39074)、[作者预印本](https://arxiv.org/abs/1710.03554)、[ASCL 登记 1611.003](https://ascl.net/1611.003) 和 [具体 3.7 公开发行](https://pypi.org/project/mpdaf/3.7/) 提供可区别的学术和软件身份。

- Ganss et al., MNRAS 543, 2374–2403 (2025), [DOI 10.1093/mnras/staf1496](https://doi.org/10.1093/mnras/staf1496)，[正式全文 §3.2](https://oup.silverchair-cdn.com/article-minimal/8250024) 明确报告将 MPDAF 用于超新星环境的公共档案研究，不只是参考文献中的引用。
- Molina et al., ApJ 944, 30 (2023), [DOI 10.3847/1538-4357/acaa9b](https://doi.org/10.3847/1538-4357/acaa9b)，[作者稿 §II.2](https://arxiv.org/html/2212.05295) 报告实际使用，还披露一个未能得到结果的案例。此处依据作者稿，未独立获取正式版全文。

两组研究作者与已查软件论文、ASCL 及官方贡献者名单无姓名重合；该事实不排除其他合作关联。两处相关段落未明确运行版本，不能用后来的 3.7 发布代替当时版本。两篇证实外部科研采用，不代表相同版本独立复现、全场景性能、生产部署或本项目理论得到验证。此正对照说明软件科学使用证据可以与期刊成果和版本身份分别查证。

## 本仓库的公开发行身份（2026-12-28 元数据核查）

以 [固定工作提交 e186011](https://github.com/samoko-lion/optics/tree/e1860113246297d4dec3ae33ac85c8ce2394cb6d2d82bbfb579075c44e2865b1) 为目录核查基准。当天 [仓库 API](https://api.github.com/repos/samoko-lion/optics) 返回公开且 `license=null`；[Releases 列表](https://github.com/samoko-lion/optics/releases) 与 [Git 标签引用 API](https://api.github.com/repos/samoko-lion/optics/git/matching-refs/tags/) 的 API 查询均成功返回空列表。固定版本根目录及早期 MUSE/XDF `repro`、`data`（分别 9、6 项）、本 `public-astronomy` 目录（7 项）未单列以许可命名的文件。仅核对文件名，未读取归档软件或其他内容。

现有 Git 提交可引用固定工作快照，但此次未建立单独软件发行版或明确软件授权的证据。可参照 GitHub 的[发行说明](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)与[许可识别说明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)。仓库公开、目录数据许可、软件许可及独立软件发行须分开；不是全仓库许可不存在的判定，也没有核查文件内声明或外部发行渠道。本次不变更任何许可或可见性。
