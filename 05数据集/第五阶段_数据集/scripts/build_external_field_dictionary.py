#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build 12_外部数据字段字典_Altay_v1.0.csv (compliant dictionary for acquired external data).

Meanings for many attitude items are taken from the authors' washing R script recode labels;
others are read directly from the variable name. Exact original question wording remains in the
authors' Qualtrics QSF (downloaded during the check); we mark that boundary in the notes.
"""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent.parent
out = ROOT / "12_外部数据字段字典_Altay_v1.0.csv"

rows = [
    ("PROLIFIC_PID", "参与者匿名ID", "wide 与 long", "string", "1971 个唯一值，例如 54846df3…", "—", "Prolific 匿名参与者识别码；作者已去标识", "是（唯一键/人数）", "不包含姓名/联系方式；不能重识别"),
    ("Q504", "注意力检查题文本", "wide 与 long", "string", "文本，示例“I pay attention”；21 个不同文本", "—", "原 QSF 为注意力检查：要求写“I pay attention”后回答是否同意朋友；作者清理后保留文本", "否", "原题面见 QSF；非主结果"),
    ("Trust_news_pre", "对新闻的信任（前测）", "wide 与 long", "integer", "1–7", "1–7 量表分", "据变量名：新闻信任前测；题面/锚点见原 QSF", "否", "前后测配对；不能当我们的主结果"),
    ("Trust_journalist_pre", "对新闻记者的信任（前测）", "wide 与 long", "integer", "1–7", "1–7 量表分", "据变量名：记者信任前测", "否", "同上"),
    ("Trust_news_SM_pre", "对社交媒体新闻的信任（前测）", "wide 与 long", "integer", "1–7", "1–7 量表分", "据变量名：社交媒体新闻信任前测；SM=social media", "否", "同上"),
    ("Trust_news_post", "对新闻的信任（后测）", "wide 与 long", "integer", "1–7", "1–7 量表分", "据变量名：新闻信任后测", "否", "同上"),
    ("Trust_journalist_post", "对新闻记者的信任（后测）", "wide 与 long", "integer", "1–7", "1–7 量表分", "据变量名：记者信任后测", "否", "同上"),
    ("Trust_news_SM_post", "对社交媒体新闻的信任（后测）", "wide 与 long", "integer", "1–7", "1–7 量表分", "据变量名：社交媒体新闻信任后测", "否", "同上"),
    ("distrust_AI_writing_accurate_news", "AI 写准确新闻的不信任", "wide 与 long", "integer", "1–7", "1–7 量表分", "据变量名；在数据中与 trust_AI_writing_accurate_news 数值镜像（1↔7）", "否", "不可当我们的 review_belief"),
    ("trust_AI_writing_accurate_news", "AI 写准确新闻的信任", "wide 与 long", "integer", "1–7", "1–7 量表分", "R 脚本给出的题面标签：“I trust AI to write accurate news articles”", "否", "非我们的主结果"),
    ("worry_AI_false_news", "担心 AI 制造假新闻", "wide 与 long", "integer", "1–7", "1–7 量表分", "R 脚本标签：“I worry that AI will be used to create false news”", "否", "态度项"),
    ("news_shouldnt_use_AI", "认为报纸不应发 AI 文章", "wide 与 long", "integer", "1–7", "1–7 量表分", "R 脚本标签：“Newspapers should not publish articles written by AI”", "否", "态度项"),
    ("ability_to_tell_AI_news", "自评能分辨 AI 新闻", "wide 与 long", "integer", "1–7", "1–7 量表分", "R 脚本标签：“I can tell if an article has been written by a human or IA”[原文拼写 IA]", "否", "态度项"),
    ("support_label_AI_news", "支持给 AI 新闻文章加标签", "wide 与 long", "integer", "1–7", "1–7 量表分", "R 脚本标签：“News articles written by AI should be labeled as such on social media”", "否", "态度项"),
    ("support_label_AI_general", "支持给 AI 生成内容加标签", "wide 与 long", "integer", "1–7", "1–7 量表分", "R 脚本标签：“AI-generated content should be labeled as such on social media”", "否", "态度项"),
    ("support_label_false", "支持给虚假新闻加标签", "wide 与 long", "integer", "1–7", "1–7 量表分", "R 脚本标签：“False news should be labeled as false on social media”", "否", "态度项"),
    ("Condition", "实验条件（5 类）", "wide 与 long", "string", "Control / Correct / Missing / Noise / FalseLabel", "—", "作者的 5 个条件；不是本项目 wording×review 的 2×2", "是（各条件人数）", "宽表：Control 395、Correct 393、FalseLabel 393、Missing 394、Noise 396"),
    ("Set", "刺激集 A/B", "wide 与 long", "string", "A / B（wide：A 986、B 985）", "—", "作者两个新闻标题集合；每人一个", "是（每人一个 Set）", "与我们的 story/version 不同"),
    ("DV", "结果变量分配", "wide 与 long", "string", "Accuracy / Sharing（987 / 984 人）", "—", "每个参与者只测一种结果变量；Accuracy=标题准确性评价，Sharing=分享意愿", "是（每人的 DV）", "非本项目 credibility_mean"),
    ("News_number", "新闻编号", "wide 与 long", "integer", "long：1–8；wide 因取每人首行只见 1", "编号", "同一参与者内的新闻编号（1–8）；宽表不是设计变量", "是（长表结构）", "宽表只保留每人第一行，不能用来分析新闻差异"),
    ("True_False", "新闻真假版本", "wide 与 long", "boolean", "long：True / False；wide 因取每人首行只见 False", "—", "同一 News_number 的真/假版本；是唯一键必需项", "是（长表结构）", "宽表只保留首行；只用宽表会误判"),
    ("AI_Human", "真实来源", "wide 与 long", "string", "AI / human", "—", "标题实际由 AI 或人类写（作者的 ground truth）", "否（仅结构了解）", "非我们被试看到的标签"),
    ("Label", "显示标签", "wide 与 long", "string", "no / AI / false", "—", "参与者看到的标签种类；与 AI_Human 交叉可看错标", "否", "不是两种 AI 措辞"),
    ("Political_orientation", "政治倾向", "wide 与 long", "string", "Independent / Republican / Democrat", "—", "作者样本的政治倾向（自报）", "否", "外部样本背景"),
    ("Sex", "性别", "wide 与 long", "string", "Female / Male（988 / 983 人）", "—", "作者样本性别", "否", "外部样本背景"),
    ("effect_labeling_belief", "自报标签对信念的影响", "wide 与 long", "integer", "观测 3–7，5 个不同取值", "1–7 量表分", "RQ3 自报受 AI 标签影响信念的量（据变量名/RQ3脚本）", "否", "题面/锚点见原 QSF；不是我们的 review_belief"),
    ("effect_labeling_sharing", "自报标签对分享的影响", "wide 与 long", "integer", "观测 3–7，5 个不同取值", "1–7 量表分", "RQ3 自报受 AI 标签影响分享的量", "否", "同上"),
    ("Age", "年龄", "wide 与 long", "float", "0–86；均值 40.25；缺失 10 人（0.51%）；Age=0 有 1 人", "岁", "参与者年龄（wide 10 人缺）", "是（缺失/异常）", "未改值；Age=0 可能是编码异常，建议回查原码本"),
    ("Labeling_status", "标签状态组合", "wide 与 long", "string", "6 类：Human not labelled 690；AI not labelled 396；AI labelled 394；Human labeled as false 197；AI labeled as false 196；Human mislabelled 98（wide 计数）", "—", "作者由 Condition、AI_Human、Label 生成的状态分类", "否", "派生字段（作者）"),
    ("Human_mislaballed_as_AI", "人类内容被错标为 AI", "wide 与 long", "integer", "0 / 1（1: 98 人）", "—", "作者脚本：AI_Human=='human' 且 Label=='AI' → 1，否则 0", "否", "作者派生字段"),
    ("Conditions", "扩展条件（6 类）", "wide 与 long", "string", "Control 395；Missing 394；FalseLabel 393；Correct 393；Noise_unlabelled 298；Noise_mislabelled 98（wide）", "—", "作者脚本：Noise 再按 Human_mislaballed_as_AI 分为 mislabelled/unlabelled", "否", "作者派生字段"),
    ("Ratings", "结果评分", "仅 long", "integer", "1–6（无缺失；Accuracy 均 3.50，Sharing 均 2.29）", "1–6 量表分", "对当前新闻的准确度评价或分享意愿（由 DV 决定）；每名参与者 16 行", "是（范围/缺失）", "不是我们的 1–7 credibility 三题"),
]

header = ["数据集", "字段名", "中文含义", "出现表", "类型", "观测范围或取值（wide/long）", "单位", "含义依据", "本轮用于检查？", "备注"]
with open(out, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(header)
    for r in rows:
        w.writerow(["Altay & Gilardi (2024) Study 1 clean data（OSF a4y7s）"] + list(r))

# complement: interpretation caveat + source-of-definition note
md = """# 外部已取得数据字段字典（Altay & Gilardi 2024 Study 1 clean）

**文件** `12_外部数据字段字典_Altay_v1.0.csv` · 2026-12-25 · 仅用于来源/方法核验。  
**来源** OSF `a4y7s` 的 `data_wide_clean.xlsx`（1971×31）与 `data_long_clean.xlsx`（31,536×32），SHA-256 见 `06` 报告。

- 31 个 wide 列 + long 多出的 `Ratings` 共 32 列，逐字段给出类型、观测范围、单位、含义依据、是否本轮用于检查。
- **已取得数据** = 读者手里这份外部数据；它不是本项目主数据。**主数据字典**见 [04_数据字典_v1.0.csv](04_数据字典_v1.0.csv)。
- “含义依据”列注明是来自 R 脚本 recode 标签、变量名，还是本轮只读观测；**确切原题文字/锚点仍在作者的 Qualtrics QSF 里**（`Study 1/Materials/Qualtrics.qsf`，本轮已下载读过注意力题 Q504；未读全部题面，不能声称全部原文核过）。
- 已核过的结构：wide 是“每人首行”的宽表（所以 wide 的 News_number=1、True_False=False 不是设计变量；必须用 long 做设计结构检查）；long 的 `DV` 为每名参与者一个（Accuracy 987 人 / Sharing 984 人）。
- 派生（作者脚本）：`Human_mislaballed_as_AI` = (AI_Human=="human" & Label=="AI")；`Conditions` 把 Noise 分为 Noise_mislabelled / Noise_unlabelled；`Labeling_status` 亦有六类组合。**这些是对外部数据作检查，不是改写；我们未重写原字段。**
- 与 Q04 的边界：该数据的 5 类 Condition 与 `AI_Human`/`Label` 不是我们的 wording×review 2×2；`Ratings` 不是 credibility 三题；没有 `review_belief`/`writing_ability`。只用它做质量/方法演练，不能检验 H1–H3。
"""
(ROOT / "12_外部数据字段字典_Altay_v1.0.md").write_text(md, encoding="utf-8")
print("wrote", out, "with", len(rows), "fields")
