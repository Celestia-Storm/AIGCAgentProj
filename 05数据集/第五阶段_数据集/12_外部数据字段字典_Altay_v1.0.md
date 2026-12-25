# 外部已取得数据字段字典（Altay & Gilardi 2024 Study 1 clean）

**文件** `12_外部数据字段字典_Altay_v1.0.csv` · 2026-12-25 · 仅用于来源/方法核验。  
**来源** OSF `a4y7s` 的 `data_wide_clean.xlsx`（1971×31）与 `data_long_clean.xlsx`（31,536×32），SHA-256 见 `06` 报告。

- 31 个 wide 列 + long 多出的 `Ratings` 共 32 列，逐字段给出类型、观测范围、单位、含义依据、是否本轮用于检查。
- **已取得数据** = 读者手里这份外部数据；它不是本项目主数据。**主数据字典**见 [04_数据字典_v1.0.csv](04_数据字典_v1.0.csv)。
- “含义依据”列注明是来自 R 脚本 recode 标签、变量名，还是本轮只读观测；**确切原题文字/锚点仍在作者的 Qualtrics QSF 里**（`Study 1/Materials/Qualtrics.qsf`，本轮已下载读过注意力题 Q504；未读全部题面，不能声称全部原文核过）。
- 已核过的结构：wide 是“每人首行”的宽表（所以 wide 的 News_number=1、True_False=False 不是设计变量；必须用 long 做设计结构检查）；long 的 `DV` 为每名参与者一个（Accuracy 987 人 / Sharing 984 人）。
- 派生（作者脚本）：`Human_mislaballed_as_AI` = (AI_Human=="human" & Label=="AI")；`Conditions` 把 Noise 分为 Noise_mislabelled / Noise_unlabelled；`Labeling_status` 亦有六类组合。**这些是对外部数据作检查，不是改写；我们未重写原字段。**
- 与 Q04 的边界：该数据的 5 类 Condition 与 `AI_Human`/`Label` 不是我们的 wording×review 2×2；`Ratings` 不是 credibility 三题；没有 `review_belief`/`writing_ability`。只用它做质量/方法演练，不能检验 H1–H3。
