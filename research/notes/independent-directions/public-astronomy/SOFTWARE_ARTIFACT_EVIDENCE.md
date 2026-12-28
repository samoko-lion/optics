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
