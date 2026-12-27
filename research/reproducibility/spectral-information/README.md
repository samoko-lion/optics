# 宽带成像与标签证明的复现材料

以下是基于 `f623954` 的有限符号检查与精确算例。记录只覆盖给定的代数关系和样例，完整的解析证明与独立人审另行判断。

[七阶段总览](../../notes/general/foundations/Optics-七阶段研究总览.md) · [数学复核记录](../../reviews/general/mathematical/foundations/Optics-数学复核记录.md) · [第五卷反例导向复审](../../reviews/annular-pupil/mathematical/labels-and-masks/Optics-V-反例导向复审.md)

## 早期符号检查

| 脚本 | 已记录的范围 |
| --- | --- |
| [第一、二卷](Optics-符号复核.py) | 100 个标量等式，涉及端点通量、系数恒等式与移位配对 |
| [第三至第五卷](Optics-III-V-check.py) | 90 项核对，涉及谱矩、外推、清孔方程、秩和变差 |

以上脚本使用 Python 3.14.3 和 SymPy 1.14.0。

## 第五卷的精确证书

直接在本目录执行以下两条命令即可读取已保存的系数，验算只需 Python 3 标准库。

~~~powershell
python -I -B -S -X utf8 ./v5/独立验算.py
python -I -B -S -X utf8 ./v5/退化标签.py
~~~

[系数表](v5/分离算子系数.json) · [独立验算](v5/独立验算.py) · [退化标签](v5/退化标签.py) · [已有运行记录](v5/运行记录.txt)

系数表按微分阶数 1 至 12 排列，每一阶含多项式从 0 到 15 次的系数。每对数值 $[a,b]$ 表示 $a+b\sqrt2$。独立验算器按 Euler 基验证八组多项式恒等式和八次系数破坏对照。[生成器](v5/生成系数.py)依赖 python-flint 0.9.0，运行时会重写同目录的系数表，建议在副本中重新生成。

[原始复核证书包](Optics-V-复核证书.zip)保留了原始复审文本、三份被引用的证明、脚本、系数表、运行记录及 SHA256SUMS.txt。归档到各主题目录的复审报告已改用仓库相对链接。下表第一行校验包内被审的原稿（提交 `f549684`）。[第五卷现行稿](../../theory/annular-pupil/spectral-information/Optics-V-labels.md)已修订 §§5.2–5.3，原稿哈希不适用于现行稿。其余五个解包文件仍与包内成员逐字节相同。

| 文件 | SHA-256 |
| --- | --- |
| 包内原稿 `Optics-V-labels.md` | `ca27e4e628a8de6ac8d2d99edf68e8e8855c6802b1f10e9e6c345ffbe7a40e92` |
| [生成系数.py](v5/生成系数.py) | `9a2c9d276887c7474f7a0be41e5f1c3b0888aec9e363bb0aa50ebcdca8d6e56d` |
| [独立验算.py](v5/独立验算.py) | `5f40585b3dcdef45e6a05f5b9dc3fa589a2332d7afc832e5fa395bcab9c28ae9` |
| [退化标签.py](v5/退化标签.py) | `83bd80e32288ea80e086c16cd40c605d917b4c0befbb549e91c823a3ab745904` |
| [分离算子系数.json](v5/分离算子系数.json) | `c5469538fca29e61023840f7c6021c9bb0e044b6e459cbd24e5504082a888acf` |
| [运行记录.txt](v5/运行记录.txt) | `0d8093bbed79913c7676f2a97adcf47e3cf43aa79d50bb62b95f4f5bbb72c98b` |
| [Optics-V-复核证书.zip](Optics-V-复核证书.zip) | `13d218775a101669da41acb4855d0a643d5cd25215e40b513098a05b90630cd5` |
