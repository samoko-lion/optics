# 复现
建议用独立 Python 环境安装 `requirements.txt`。原始观测和输出数值的哈希分开；根目录的 `SHA256SUMS.txt` 用于核对交付文件，不证明仪器标定准确。可在解压后的顶层目录运行 `sha256sum -c SHA256SUMS.txt`。

## MUSE / XDF 公开小切片（随包）
```sh
cd repro/MUSE-XDF
python measure.py
```
对照 `values.txt`。数据见 `data/MUSE-XDF/`。脚本对每个固定孔径和双线窗口报告线通量、连续谱、对角方差和邻窗参照。对角方差不是完整空间/谱协方差。哈勃裁剪来自 STScI 公开 XDF 60 mas 版；`xdf.py` 如运行会重新请求四个数据产品的公开 FITS 局部字节、核验范围并检验共同覆盖，输出写到脚本工作目录。随包的数据已经过这一步，无需下载便可查看。均为发布方公开产品的小裁剪，继续引用 [Bacon et al. DR2](https://doi.org/10.1051/0004-6361/202244187) 和 [XDF 项目](https://archive.stsci.edu/prepds/xdf/)。

MUSE 的 ESO SODA 公共端点为 `https://dataportal.eso.org/dataPortal/soda/sync`；`ID=ivo://eso.org/ID?ADP.2023-04-11T12:41:59.145`，`CIRCLE=53.187823 -27.794047 0.001111111111111`；host 的 `BAND=6.60e-7 6.80e-7`，另一个源用 `BAND=7.76e-7 7.92e-7`（m）。这是约 2 MB 的子立方，不需要下载 26 GB 全数据。

## JWST F444W（随包代码及保存结果，原始文件另取）
```sh
cd repro/JWST-F444W
sh download_public_inputs.sh
python scorer.py
```
两套公开观测用于比较 F444W 残差；脚本在指定环带上配准和拟合，以不同环带评分。下载共约 280 MB，严格检查输入 SHA-256，包中不复制所有原始观测。为重复研究阶段名称，报告文件 `scores.txt` 保留英文指标和原始数值。结果解释见同目录 README。历史其他阶段的关键数据概览见 STAGE-LOG，不声称这些阶段的所有脚本都包含在这里。
