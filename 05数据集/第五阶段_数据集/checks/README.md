# 检查结果概览（checks）

这些 JSON 是 [scripts/quality_checks.py](../scripts/quality_checks.py) 的真实输出（2026-12-25，Python 3.12.14 / pandas 3.0.1 / openpyxl 3.1.5）。  
**Altay 是外部数据；SYNTHETIC 是假数据。两者都不是本项目的主数据。**

## 1. altay_gilardi_study1_quality.json

- 对象：Altay & Gilardi (2024) Study 1 clean data（OSF `a4y7s`）
- shapes：wide 1971×31；long 31,536×32
- summary：**12 pass / 2 warn / 0 fail**
- 两个警告：
  1. 少 `True_False` 的“键”会产生 15,768 个假重复（WARNING，不是数据缺陷；正确键有 0 重复）。
  2. Age 缺失 10 人，且 Age=0 1 人（同时是唯一 <18）→ 待回查，没有改值。

主要 pass：1971 唯一参与者；每人 16 行；正确唯一键 31,536/31,536；DV 每参与者一个（Accuracy 987 / Sharing 984）；Ratings 无缺失、整数 1–6；Condition 五类（Control 395, Correct 393, FalseLabel 393, Missing 394, Noise 396）。

## 2. synthetic_method_test_quality.json

- `data_origin`: **SYNTHETIC_METHOD_TEST — NOT HUMAN-SUBJECT DATA**
- clean：384 行，23/23 项通过。
- faulty：385 行，**16 项失败信号**（10 类故意注入错误，其中若干触发多个检查）。
- 失败项：response_id unique 1；one response per reader×story 1；condition mapping 1；each reader one condition 1；every story in all four conditions 3；order permutation 2；credibility range 1；credibility items complete 1；credibility_mean match 2；no mean when item missing 1；label_recall allowed 1；label_recall_correct 2；review_text consistency 1；story_id exists 1；response/version consistency 2；response/reader condition consistency 1。
- 这些失败是**预期的**（由注入的错误造成），不是数据事故；只证明检查规则会报警。

## 3. 怎么复算

见 [../00_README_交付说明.md](../00_README_交付说明.md) 第 6 节。需要两个 Altay xlsx（本次从 OSF 公开下载；SHA-256 见报告与 JSON）——它们已随过程文件归档在 `D:\AI-driven\_归档\第五阶段_过程归档_v1.0.zip` 的 `过程文件/_site/downloads/a4y7s/Study 1/Data and Stats/Clean data/`；解压后可复算。最终交付包本身不含外部数据集文件。
