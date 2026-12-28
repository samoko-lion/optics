# R4　正文与附录统一版

[英文导读与三篇正文](Optics-R4-Reader.pdf)共 32 页，可从首页跳转到各篇。完整证明和数值方法见下表第一列。每篇为一份连续编译的文稿。讨论之后就是附录 A、B、C，末尾只有一套作者声明和一份去重的参考文献表。中文书签可以直接定位章节、定理和关键图件。

| 论文与连读版 | 附录 A 起始页 | 附录 B 起始页 | 附录 C 起始页 | 供单独整理的正文和补充材料 |
|---|---:|---:|---:|---|
| [I　环形孔径与光谱矩，33 页](I/Optics-I-R4-Unified.pdf) | 10 | 18 | 26 | [正文](I/Optics-I-R4-Article.pdf) · [Supplement 1](I/Optics-I-R4-Supplement-1.pdf) |
| [II　Airy 成像与协方差，30 页](II/Optics-II-R4-Unified.pdf) | 10 | 14 | 20 | [正文](II/Optics-II-R4-Article.pdf) · [Supplement 1](II/Optics-II-R4-Supplement-1.pdf) |
| [III　最少光谱标签数，43 页](III/Optics-III-R4-Unified.pdf) | 11 | 22 | 34 | [正文](III/Optics-III-R4-Article.pdf) · [Supplement 1](III/Optics-III-R4-Supplement-1.pdf) |

## 每篇先看什么

- **I**　两倍波段上的三次原始矩可以确定，波长方差仍可有歧义。附录 C.6 比较两种环形孔径能隐藏多大的平均光子能量差。两条阈值要求精确连续观测。
- **II**　总光谱已知时，色散校正仍可能缺少颜色与源位置的相关量。第 5.5 节与附录 C.6 说明第二个端口如何补回它，并给出分光偏差界。全焦面光子抽样另有读出条件。
- **III**　两个源可以有相同的普通图像和端口总量，却在中心方窗有不同的短波命中占比。第 2.1 节和附录 C.6 区分两个已知候选源，定理 1 则要求对整类光源保证恢复。第三篇引用第一篇的普通成像分类。

## 选择哪种文件

- 各卷的 `Integrated/paper.tex` 是一份从标题到参考文献的完整源文件，正文沿用原来的公式编号，附录按 A1、B1、C1 等编号。除同目录的图件和模板文件外，不依赖其他项目。
- 各卷的 `Article/article.tex` 与 `Supplement/supplement.tex` 用于按照刊方习惯分别整理正文与补充材料。三组证明与计算在补充文档内连排，章节仍为 A、B、C，公式、图、表分别使用连续 S 编号。正文与补充材料均有各自所需的参考文献。
- [Optica 专项说明](https://opg.optica.org/content/author/portal/item/style-supplementary-materials-optica/)通常建议单篇论文配一份补充 PDF，正文需可独立阅读。[出版集团通用说明](https://opg.optica.org/content/author/portal/item/style-supplementary-materials)也介绍了由原生 Word 或 LaTeX 文件生成 PDF 的流程。这里采用[官方模板页](https://opg.optica.org/content/author/portal/item/templates-default/)提供的正文类和[独立补充材料模板](https://www.overleaf.com/latex/templates/latex-template-for-preparing-supplementary-material-for-submission-to-optica-publishing-groups-journals/tzgytvsqrftn)。

## 附录对应关系

- 第一篇的 A 给出光学分离和两个阈值的证明，B 处理有限采样与光子数，C 给出正源、数值核算及孔径选择。
- 第二篇的 A 讨论外部光谱信息，B 推导同图源的协方差差值，C 给出严格界、光子仿真和两个端口的校正。
- 第三篇的 A 证明分光标签数，B 处理全源恢复与有限分辨率，C 给出数值对照和有限计数判别。原第一份补充文件内部的 A–D 四节顺次对应新 A.1–A.4。正文和补充文件中引用第一篇的节号指向同版本的第一篇。

## 修改和重建

可以在相应目录中运行 `tectonic --untrusted paper.tex`，或将文件名换为 `article.tex`、`supplement.tex`。保留官方模板附带的目录结构和文件。三个版本的源文件相互独立，修改任意版本时需要在拟使用的其他版本中同步科学内容。

若需重建带导航的 PDF，安装 Tectonic 和 PyMuPDF 后，在本目录运行 `python -B -X utf8 build.py`。只重建第二篇连读版可用 `python -B -X utf8 build.py II Integrated`。输出写入 `rebuilt`。附带 `verification.json` 记录合并时的核对结果，`SHA256SUMS.txt` 给出交付文件摘要。

在本目录运行 `python -B -X utf8 Guide/build_reader.py` 可以从随附的三份正文 PDF 生成英文阅读册。加 `--rebuilt` 使用上一条命令重建的正文，输出在 `Guide/rebuilt/`。各篇 `references.bib` 供查阅，文稿编译使用各个 TeX 文件末尾的内嵌文献表。

本套文档仍为内部研究稿。正式署名、单位、资助和披露待作者确认。正文与附录保留 R4 的实质内容。合并核验涵盖公式、图件、表格、章节编号和文献引用。[数值脚本与复算证书](../../reproducibility/optica-r4/)和[可编辑图源](../../figures/optica-r4/)按研究用途分别存放。文稿尚未经独立人工复审或投稿。
