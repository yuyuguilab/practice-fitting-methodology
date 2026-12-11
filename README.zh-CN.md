[English](README.md) | **简体中文**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23488465.svg)](https://doi.org/10.5281/zenodo.23488465)

# 拟合实践：前沿模型训练的数据方法论

**余玉桂**（余玉桂战略研究室）

[AGI 人本拟合论](https://github.com/yuyuguilab/practice-fitting-theory)系列论文之一。存量有墙，流量无墙——**而流量需要一个栈**：横跨一个数据栈（采集 → 清洗 → 吸收三个流水线层，治理带横贯所有阶段）的十四个协议要素，按三条线组织，把人类实践变成可训练的数据供给。

本文是 **AGI 人本拟合论**（human-referential fitting theory，[概念 DOI 10.5281/zenodo.23391808](https://doi.org/10.5281/zenodo.23391808)）的工程姊妹篇。两篇的分工：理论篇回答“拟合什么”——拟合对象是人类的实践，而非作品；本文回答“怎么拟合”——给出把实践变成可训练数据供给的完整流水线。

## 就绪度审计数字一览

八条 2026 年前沿模型训练流水线（DeepSeek-V4.1-Flash、MiMo-V2.6、GLM-5、Kimi K3、Qwen3-Coder-Next、GPT-6 Sol/Luna、Claude Opus 5.5、Grok V9-Medium），按十四个要素的披露实现度评分（0–3 级），每个计分格附逐字引文与定位符：

- 总分 **33 / 112**（均级 0.295）；89 格（79.5%）为零，14 格为 1 级，8 格为 2 级，1 格为 3 级
- 三线彼此分开：**生产 0.411 > 治理 0.292 > 分布 0.094**
- 四个要素在全部八份披露材料中缺席：类型空间（C1）、覆盖监测器（C2）、覆盖仪表盘（C4）、出处分层（C10）
- 矩阵中唯一的 3 级格：MiMo-V2.6 的伪失败甄别（C8）
- 离方法论最近的流水线：DeepSeek-V4.1-Flash（7 分，均值 0.500）

## 十四个要素

**分布 = 类型化的全谱覆盖（C1–C4）**：类型空间 · 覆盖监测器 · 覆盖驱动采集 · 覆盖仪表盘。
**生产 = 永续采集（C5–C11）**：生产遥测 · 组织化失败提交 · 三段式失败记录 · 伪失败甄别 · 域条件化混合 · 出处分层 · 三层吸收。
**治理 = 多元聚合（C12–C14）**：聚合机制 · 验证器制度化 · 同意与可行集。

每个要素给出操作性定义、协议规范（失败最不易从定义看出的五个要素另给出失败模式），以及与规范明确分开的既有实现小结。

## 编译

```bash
tectonic paper_zh.tex   # 中文版
tectonic paper.tex      # 英文版
```

依赖 [tectonic](https://tectonic-typesetting.dev/)；首次编译从网络下载 CTAN 资源包，之后可用 `tectonic --only-cached` 离线编译。

## 仓库内容

| 路径 | 内容 |
|---|---|
| `paper_zh.pdf` / `paper.pdf` | 中英文稿件（含 LaTeX 源码） |
| `analysis/matrix_cells.csv` | 完整 8×14 审计矩阵：112 格，含级别、置信度、边界规则、逐字引文、定位符、来源文档与访问日期（2026-10-16）；89 个零分格保留检索痕迹；级别为仲裁后的级别 |
| `analysis/codebook.md` | 编码手册（1.1 版）：构念、语料规则、0–3 量表、边界规则、检索程序、信度子协议（计划与执行）、裁定标准与变更日志 |
| `analysis/quotes.json` | 全部计分格的英文逐字引文与定位符 |
| `analysis/coding_data.py` | 重建矩阵、表 1–4、敏感性分析与两幅图 |
| `analysis/number_citations.py` | 参考文献重编号工具 |
| `analysis/kappa_recoding_v1.json` | 第一轮：预注册的 20% 样本（23 格）盲重编码，含两次编码与结果 |
| `analysis/kappa_recoding_v2.json` | 第二轮：另外两位编码者对全部 23 个计分格的补充盲重编码，含事先固定的设计、裁定标准、仲裁结果与原级别 |
| `analysis/kappa_recoding_v2_prompt.txt` | 给第二轮两位盲编码者的完整提示 |
| `analysis/kappa_recode_compute.py` | 重算两轮一致率、Cohen's κ 与自助法区间的脚本 |
| `figures/` | 图 1（数据栈）与图 2（就绪度热图），矢量 PDF 与 300 dpi PNG |

## 复现

```bash
python3 analysis/coding_data.py              # 矩阵、表格、图件
python3 -I analysis/kappa_recode_compute.py  # 两轮一致率统计
```

审计由单一编码者编码，即一个在作者监督下工作的 AI 编码智能体，依冻结的编码手册进行。此后进行了两轮盲重编码，每轮都由新启动的 AI 编码智能体执行。

- **第一轮，预注册**（20% 样本，23 格，2026-11-06）：原始一致率 0.913（21/23），Cohen's κ = 0.716（预注册门槛 0.70，通过），二次加权 κ = 0.882。
- **第二轮，补充**（全部 23 个计分格，2026-12-10）：两位编码者在 19 个非锚点格上均未达到门槛（κ = 0.120 与 0.329）。十个争议格由另外两位盲读者仲裁，两人全部一致；五个级别得到修订，矩阵总分由 32 升至 33。

2026-10-16 的原级别保留在 `analysis/kappa_recoding_v2.json` 中。全部编码断言可经 `matrix_cells.csv` 中的逐字引文回溯。

## 引用

余玉桂. 拟合实践：前沿模型训练的数据方法论. Zenodo, v1.2.0. doi:[10.5281/zenodo.23488465](https://doi.org/10.5281/zenodo.23488465)（概念 DOI，解析到最新版本）.

```bibtex
@article{yu2026methodology,
  author  = {Yugui Yu},
  title   = {Fitting the Practice: A Data Methodology for Frontier Model Training},
  journal = {Zenodo},
  year    = {2026},
  version = {v1.2.0},
  doi     = {10.5281/zenodo.23488465},
  url     = {https://doi.org/10.5281/zenodo.23488465}
}
```

## 相关工作（同一研究纲领）

- **理论**：《拟合实践，而非作品：AGI 人本拟合论》（[10.5281/zenodo.23391808](https://doi.org/10.5281/zenodo.23391808)，[GitHub](https://github.com/yuyuguilab/practice-fitting-theory)）
- **失败数据审计**：《成功给方向，失败给精度》（[10.5281/zenodo.23355929](https://doi.org/10.5281/zenodo.23355929)，[GitHub](https://github.com/yuyuguilab/failure-data-audit)）

## 许可

`analysis/` 中的代码采用 MIT 许可（见 [LICENSE](LICENSE)）；稿件、图表与编码数据采用 CC BY 4.0。
