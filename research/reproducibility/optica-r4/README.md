# Optica 研究稿 R4　复算材料

与[三篇正文及附录](../../manuscripts/optica-r4/)对应。各篇正文引用的程序与数据路径均相对下表的卷目录。数学证书核验指定恒等式或界。光学传播、有限光子模拟与统计拟合给出模型内的计算结果，不能替代完整证明或真实仪器实验。

| 目录 | 主要内容 | R4 新增数据 |
|---|---|---|
| [I](I/) | 两个临界源对、有限位置、平均光子能量的上下界 | [同波段孔径比较](I/evidence/R4/energy.json) |
| [II](II/) | 协方差差值的严格界、色散余项分光、XDF 模板与全焦面抽样 | [标记矩](II/evidence/R4/airy.json)、[方窗差](II/evidence/R4/airy_slice.csv) |
| [III](III/) | 端口零场、分光反转、有限预算拟合与二选一 | [等总量正源对](III/evidence/R4/comparison.json)、[窗口差](III/evidence/R4/slice.csv)、[误判率](III/evidence/R4/photon_test.csv) |

## 如何复算

在所选卷目录中执行以下命令。记录环境为 Python 3.14.3。每卷的 `requirements.txt` 列出对应依赖，复算时保留 Python 默认断言。

```powershell
python -B -X utf8 verify.py archive
python -B -X utf8 verify.py core
python -B -X utf8 verify.py full
```

`archive` 只使用标准库核对文件摘要。`core` 验算关键代数关系及数值界。`full` 继续复算成像概率和统计量，第三篇还会重新拟合有限估计器。历史结果见各卷的 `verification/logs/`，新日志和计算输出写到 `rebuilt/checks/`。修改过输入后，文件摘要会与本次归档不同。

- **I 和 III**　[Columbia CAVE](https://cave.cs.columbia.edu/repository/Multispectral) 的场景提供合成源的纹理。默认从随附的中间数组开始。若使用原始压缩包，可执行 `python -B -X utf8 verify.py full --cave "D:\data\complete_ms_data.zip"`。原始数据的来源和摘要记录在两卷各自的 `evidence/cave.json`。
- **II**　复用[早期研究中已归档的 XDF 切片](../../early-projects/2026-12-21/data/MUSE-XDF/)，按 [checksums.json](II/inputs/checksums.json) 核对四个输入。默认从光子重复实验记录复算统计量。执行 `python -B -X utf8 verify.py full --photons` 从原种子重新抽取 1.8 亿个入射事件。
- **重绘**　运行各卷的 `python -B -X utf8 draw_results.py`，第三篇等总量图另用 `python -B -X utf8 verification/new/port_figure.py`。结果在 `rebuilt/figures/`。三张成像机制图及 TikZ 源见[图件目录](../../figures/optica-r4/)。

各卷 `evidence/sources.json` 记录早期计算输入的来源及摘要，`evidence/R4/` 保留第四版新增的结果。第三篇 `verification/new/` 包含该实验所需的两个初始正源与验证函数。内部研究材料的署名、优先权和独立人工核验仍待确认。
