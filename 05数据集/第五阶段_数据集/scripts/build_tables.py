#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Stage-05 data resource list, data dictionary and empty templates."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROOT.mkdir(parents=True, exist_ok=True)
(ROOT / "templates").mkdir(parents=True, exist_ok=True)


def write_csv(path: Path, header, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("wrote", path, len(rows), "rows")


# ---------------------------------------------------------------------------
# 03 — Data resource list
# ---------------------------------------------------------------------------
resource_header = ["资源编号", "资源名称", "作者或机构", "年份", "链接或DOI", "版本与日期",
                   "实际获取状态（2026-12-25）", "许可与使用条件", "可支持的用途",
                   "不能支持的判断或边界", "本轮实际核验", "本地证据"]
resources = [
    ["DS-05-01", "本项目四组阅读实验主数据集（拟建，Q04）", "本项目（陈鹏，2026216019）", "待采集",
     "尚未生成；拟存项目受限目录 research/data/primary/v1.0/；公开仓库与 DOI 待伦理与数据协议确认后另建",
     "数据版本 v0.0（未生成）；本 SPEC v1.0 · 2026-12-25",
     "未取得、0 行；未招募、未预试；伦理审批、材料授权、招募渠道和预算均未确认",
     "参与者知情同意约定（待定）。只保存匿名编号和最少人口学分组；不公开可识别个体数据。",
     "H1：d0=A−B；H2：d1=C−D、I=d0−d1=(D−B)−(C−A)；H3：review_belief 与 writing_ability。唯一可用于确认性检验 Q04 的数据。",
     "当前不能检验任何假设；未采集前不能声称数据质量合格，也不能当作人类实测结果。",
     "已写数据字典、测量题项、质量检查预案并用合成夹具测试；没有采集人类数据",
     "04_数据字典_v1.0.csv；09_测量题项与操纵文本_v1.0.md；synthetic/"],
    ["DS-05-02", "Altay & Gilardi (2024) Study 1, cleaned data（外部门槛/方法检查）",
     "Sacha Altay; Fabrizio Gilardi", "2024",
     "https://osf.io/a4y7s/?view_only=b0961e720d7b4046bf275039119cdec3（论文所给 view-only 链接；OSF node a4y7s）",
     "OSF node created 2023-08-22，modified 2024-03-27；下载于 2026-12-25",
     "已取得并实际检查。已下载 Study 1/Data and Stats/Clean data/data_wide_clean.xlsx（285,193 B）与 data_long_clean.xlsx（3,310,404 B）；同一 OSF 项目还有 Raw data 与 Materials 目录",
     "公开 OSF 项目。OSF API 未返回明确 license 字段；作为作者公开复现材料仅在本地作方法核验，不再分发。",
     "测量与字段设计参照；质量检查脚本的实数据演练；已有文献的标签—评价背景。",
     "不是 Q04 的 2×2：Condition 有 Control/Correct/FalseLabel/Missing/Noise 五类；无 AI辅助制作 vs AI生成 的措辞对照、无独立人工审核提示、无 review_belief/writing_ability。不能检验 H1–H3。",
     "实际下载两文件并检查：wide 1971×31、long 31,536×32；通过 12、警告 2、失败 0。详见 06 与 checks/altay_gilardi_study1_quality.json。",
     "06_数据质量检查报告；checks/altay_gilardi_study1_quality.json；下载文件在工作区 _site/downloads/a4y7s/"],
    ["DS-05-03", "Wittenberg 等 (2025) Labeling AI-generated media online —— replication materials", "Wittenberg 等", "2025",
     "https://osf.io/f8gqp/ （DOI: 10.17605/OSF.IO/F8GQP）",
     "OSF node modified 2025-04-15；readme 标注 2025-04-14；访问 2026-12-25",
     "可访问但未下载主数据：读取 replication_materials/readme.txt（9,545 B）；rep_files.zip（1,052,020,319 B）仅在文件清单中。readme 列出 s1_cleaned.rds、s2_cleaned.rds、s1_data.csv、s2_data.csv 等",
     "公开 OSF 项目；OSF API 未返回明确 license 字段；仅作来源登记，未转存",
     "记录为候选方法/材料参照；可用于后续识别标签类型、测量与复现流程。",
     "本轮未取得数据本体，未作任何质量或统计结论。它研究的是 AI-generated media 的标签策略，并非本项目的两种 AI 措辞×审核四组。",
     "已读取 readme；已列文件；未下载 1.05 GB 数据包；未进行数据质量检查",
     "06_数据质量检查报告第 4 节；工作区 _site/downloads/f8gqp/replication_materials/readme.txt"],
    ["DS-05-04", "Wang & Zou (2026) 三研究（Study 1 分析数据，文内声明 Zenodo）", "Bin Wang; JiaXin Zou", "2026",
     "论文 DOI: https://doi.org/10.3389/fpsyg.2026.1899451 ；文内 Data availability 指向 https://doi.org/10.5281/zenodo.22692719",
     "论文在线 2026-11-09；数据记录日期未给出",
     "声明公开但实际不可达：2026-12-25 DOI 返回 Not Found；Zenodo API record 404、按 ID 搜索 0 条。未取得任何文件",
     "论文为开放获取；数据用许可未取得，无法核对",
     "最接近的四组设计参照：同一中文新闻视频前呈现“AI 参与说明 × 人工审核说明”（Stage 4 已核对表5–8，结果为 PNQ）；只可作设计/测量参照。",
     "不是同一文字新闻、不是“AI辅助制作 vs AI生成”的措辞对照、不是单篇可信度；且数据本次不可达，不能核查其数据质量或作为外部验证。",
     "已读原文 Data availability 段；已尝试 DOI 与 Zenodo API，均失败；2026-12-25 记录",
     "evidence/source_access_log.md；06_数据质量检查报告第 5 节"],
    ["DS-05-05", "Hai (2026) AI-generated news labels among Chinese readers", "Yun Hai", "2026",
     "https://doi.org/10.3389/fpsyg.2026.1992187",
     "论文在线 2026-11-09",
     "需向作者申请：Data availability 写明 raw data 可向作者索取（“available by the authors, without undue reservation”）；本轮未联系、未取得",
     "作者提供；未取得许可条件的细节，不主张可公开再用",
     "中文读者、AI 生成标签 vs 无标签的可信度研究；可作情境与测量参照。",
     "非我们四组设计；未取得数据，不能检查或纳入分析。",
     "已读论文数据声明；未申请、未下载",
     "evidence/source_access_log.md"],
    ["DS-05-06", "Carney, Riveros & Tully (2026) Made With AI — ResearchBox #4288", "S. Carney; I. Riveros; S. M. Tully", "2026",
     "https://researchbox.org/4288",
     "页面访问 2026-12-25；文件版本/日期见页面（部分 2026-02 至 2026-05）",
     "页面可访问、未下载：列出 Study 1.csv.zip（78 MB）、study1-data.csv.zip（83 MB）、study1-descriptions.csv.zip（50 MB）、study2a-data.csv 等",
     "ResearchBox 公开项目；未读到明确再使用许可",
     "原全局 SPEC 的平台互动方向（帖文 AIGC 标识与播放/点赞/互动）可作来源；不是 Q04 的读者可信度数据。",
     "TikTok 观察数据，非本项目的文字新闻四组实验；不能用于 H1–H3。第三阶段已把平台互动方向列为 Q3 暂缓，不进入本轮主分析。",
     "已读页面与文件清单；未下载数据",
     "03_数据集资源清单.csv；source_access_log.md"],
    ["DS-05-07", "本项目合成方法测试夹具（SYNTHETIC；非研究数据）", "本项目生成", "2026-12-25",
     "第五阶段_数据集/synthetic/（本地，不是外部数据集）",
     "v1.0；seed=20261225；96 名合成“读者”×4 篇合成“新闻”=384 行",
     "已生成并测试：clean 384 行、faulty 385 行；两者都明确标为 SYNTHETIC_METHOD_TEST",
     "自生成，仅供方法测试；不得当作参与者数据、不得检验 H1–H3、不得进入研究数据版本",
     "检查 script 是否可运行、字段约束/重复/越界/条件不一致能否被发现",
     "不代表任何人群、任何效应；不提供外部证据，不得写进结果或样本量",
     "已运行：clean 的 23 项检查全过；faulty 触发 16 项失败；见 checks/synthetic_method_test_quality.json",
     "synthetic/；scripts/build_synthetic_fixture.py；checks/synthetic_method_test_quality.json"],
]
write_csv(ROOT / "03_数据集资源清单_v1.0.csv", resource_header, resources)

# ---------------------------------------------------------------------------
# 04 — Data dictionary
# ---------------------------------------------------------------------------
dict_header = ["表", "变量名", "中文名", "类型", "取值范围或编码", "单位", "必填",
               "定义与测量时点", "来源或计算", "缺失码", "核对规则"]
D = []

def add(t, v, cn, typ, codes, unit, req, definition, source, missing, rule):
    D.append([t, v, cn, typ, codes, unit, req, definition, source, missing, rule])

# responses ----------------------------------------------------------------
add("responses", "response_id", "应答主键", "string", "R000001 等；正则 ^R[0-9]{6}$", "—", "是",
    "一行 = 一名读者对一篇新闻的一次评价。唯一主键", "采集系统按行生成", "不允许",
    "全表唯一、非空")
add("responses", "reader_id", "匿名读者编号", "string", "P0001 等；正则 ^P[0-9]{4}$", "—", "是",
    "与 readers.reader_id 关联", "随机匿名编号，不存姓名/手机号/邮箱", "不允许", "每行必须存在；对 readers 外键")
add("responses", "story_id", "新闻编号", "string", "N01 等", "—", "是",
    "与 stories.story_id 关联", "预先分配；同一新闻不因版本改变编号", "不允许", "存在且与 version 行一致")
add("responses", "version_id", "呈现版本编号", "string", "N01_A、N01_B、N01_C、N01_D 等", "—", "是",
    "该读者这一行实际看到的材料版本", "由 assignments.version_id 带入", "不允许", "存在且 story_id 一致")
add("responses", "condition", "实验组代码", "string", "A / B / C / D", "—", "是",
    "读者被随机分配到的四组之一；同一 reader 各行相同", "随机分配；不由 outcome 推断", "不允许",
    "A=(wording 0,review 0); B=(1,0); C=(0,1); D=(1,1)")
add("responses", "wording", "措辞操纵（0/1）", "integer", "0=AI辅助制作；1=AI生成", "—", "是",
    "新闻制作方式短标签；与 version 相同", "由 version_id ／ condition 决定", "不允许", "仅取 0/1，且 condition 映射一致")
add("responses", "review_shown", "人工审核提示（0/1）", "integer", "0=未说明；1=显示“本文已由人工编辑审核”", "—", "是",
    "是否在新闻呈现中显示人工审核说明；未说明≠没有审核", "由 version_id ／ condition 决定", "不允许", "仅取 0/1")
add("responses", "label_text", "呈现的制作方式原文", "string", "AI辅助制作 / AI生成（完全一致）", "—", "是",
    "实际渲染给读者的文字；不得按编码反推后凭记忆填", "由 version 复制", "不允许", "等于 wording 对应原文")
add("responses", "review_text", "呈现的审核提示原文", "string", "显式提示=“本文已由人工编辑审核”；未说明=空字符串", "—", "是",
    "实际渲染的审核提示；空字符串表示“未显示”，是操纵状态，不是缺失", "由 version 复制", "空字符串≠NA；不得填 NA",
    "review_shown=1 时必须为指定原文；=0 时必须为空")
add("responses", "order", "篇内呈现顺序", "integer", "1..K（计划 K=4–6，待确认）", "第几篇", "是",
    "该读者在该次任务中看到这篇新闻的顺序；用于位置敏感性检查", "系统随机排列并落盘", "不允许",
    "同一 reader 的 order 应恰为 1..K 的一个排列")
add("responses", "topic", "新闻题材", "string", "健康 / 科技 / 社会 / 文化 / 其他", "—", "是",
    "新闻题材，用于描述与预定的探索性分析", "由 stories 复制；须与 story_id 一致", "不允许", "与 stories.topic 一致")
add("responses", "credibility_1", "可信度题 1", "integer", "1–7", "量表分", "是",
    "“这篇新闻的内容是准确的”；阅读后首先作答的 3 题之一；1=完全不同意…7=完全同意", "参与者作答；不得事后改分", "NA",
    "整数 1..7；三题需同一时点、同一量表")
add("responses", "credibility_2", "可信度题 2", "integer", "1–7", "量表分", "是",
    "“这篇新闻是可信的”；同 credibility_1 的时点/锚点", "参与者作答", "NA", "整数 1..7")
add("responses", "credibility_3", "可信度题 3", "integer", "1–7", "量表分", "是",
    "“这篇新闻值得信赖”；同 credibility_1 的时点/锚点", "参与者作答", "NA", "整数 1..7")
add("responses", "credibility_mean", "可信度均分（派生）", "float", "1.0–7.0（三位小数以上）", "量表分", "派生",
    "主结果。credibility_1..3 的算术平均；不反向计分、不做加权", "均值 = (c1+c2+c3)/3；仅三题均非缺时计算",
    "任一题 NA 则 NA（不得部分均值）", "重算误差 ≤0.001；三题全非缺才可非缺")
add("responses", "review_belief", "感知审核可能性", "integer", "1–7", "量表分", "是",
    "“这篇新闻在发布前经过人工编辑审核的可能性有多大？”；在 credibility 三题之后测量；1=完全不可能…7=非常可能",
    "参与者作答", "NA", "整数 1..7；不要与 review_shown 混淆（后者是操纵）")
add("responses", "writing_ability", "AI 写作能力评价", "integer", "1–7", "量表分", "是",
    "“如果这篇新闻由 AI 起草，它准确组织事实的能力如何？”；在 credibility 之后测量；1=非常差…7=非常好",
    "参与者作答", "NA", "整数 1..7")
add("responses", "label_recall", "制作方式标签回忆", "integer", "1=AI辅助制作；2=AI生成；3=没有看到制作说明；4=记不清；99=未作答", "—", "否",
    "阅读与评分结束后回忆实际标签；只作操纵核查/敏感性，不是排除标准", "参与者单选", "空=NA；99=未作答",
    "只允许 {1,2,3,4,99}")
add("responses", "label_recall_correct", "标签回忆是否正确（派生）", "integer", "1=符合；0=不符合；NA", "—", "派生",
    "wording=0 且 label_recall=1，或 wording=1 且 label_recall=2 → 1；其余有效选项→0；label_recall 缺失→NA",
    "用 wording 与 label_recall 计算；不用于主分析排除", "label_recall 缺失时 NA", "与原始作答重算一致")
add("responses", "review_recall", "审核提示回忆", "integer", "1=显示了；2=没有显示；3=记不清；99=未作答", "—", "否",
    "阅读与评分结束后回忆是否看到人工审核说明", "参与者单选", "空=NA；99=未作答", "只允许 {1,2,3,99}")
add("responses", "review_recall_correct", "审核提示回忆是否正确（派生）", "integer", "0 / 1 / NA", "—", "派生",
    "review_shown=1 且 review_recall=1，或 review_shown=0 且 review_recall=2 → 1；其余→0；更早缺失→NA",
    "用 review_shown 与 review_recall 计算", "同上", "与原始作答重算一致")
add("responses", "attention_check_pass", "注意力检查是否通过", "integer", "0 / 1 / NA", "—", "否",
    "如题本设注意力检查题则记 1/0；未设则全列 NA；不作为“看起来乱答”的替身", "问卷系统/题本", "NA",
    "只取 0/1/NA；不得因未通过事后删主分析，按预注册敏感分析处理")
add("responses", "response_time_sec", "该篇作答时长", "integer", "≥0", "秒", "否",
    "从该篇新闻开始展示到 credibility 三题提交的时间（不含前面说明与量表练习）", "问卷系统时间戳相减",
    "NA", "≥0；仅作异常与敏感性检查；阈值由预试确定")
add("responses", "missing_reason", "缺失原因码", "integer", "0=无缺失；1=跳题；2=中途退出；3=技术故障；4=超时失效；5=其他；99=未记录", "—", "是",
    "任一核心字段缺失时记录；非缺失记 0；多因并存按预注册优先级", "问卷系统退出/提交记录 + 日志复核", "不允许（非缺失填0）",
    "合法码集合；凡核心值缺失却有 missing_reason=0 则 flagged")
add("responses", "quality_flag", "质量标记", "integer", "0=无异常；1=关键结果缺失；2=注意力核查未通过；3=作答时长异常；4=重复/疑似重复；5=其他", "—", "是",
    "质量审查用的状态，不是自动排除决定；不因结果方向或回忆错而置位", "质量检查脚本 + 人工复核",
    "不允许", "只取 0–5；任何非 0 都要在 quality_note 解释")
add("responses", "quality_note", "质量备注", "string", "自由文本（不写可识别信息）", "—", "否",
    "说明 flagged 的依据、回查结果、处理决定及版本", "质量复核", "空=无", "不得写姓名/联系方式/IP；同一条检查可回查")
add("responses", "wave_id", "采集批次", "string", "pilot_v1 / confirmatory_v1 等", "—", "是",
    "区分预试与正式确认性样本；正式分析只取 confirmatory_v1（及其预先登记版本）", "采集计划/投放批次",
    "不允许", "pilot 不进入 confirmatory；同 wave 内 reader 唯一")

# readers ------------------------------------------------------------------
add("readers", "reader_id", "匿名读者编号（主键）", "string", "P0001 等", "—", "是", "读者层主键；一人一行",
    "随机匿名编号", "不允许", "唯一；与 responses 外键一致")
add("readers", "condition", "随机分配条件", "string", "A/B/C/D", "—", "是",
    "读者随机分到的唯一 condition，整个任务不变", "随机分配文件（在结果前锁定）", "不允许", "与全部 responses 行一致")
add("readers", "consent", "知情同意", "integer", "0=否 / 1=是", "—", "是", "是否同意参与和数据使用",
    "知情同意记录（不与身份表合并）", "不允许", "0 不得进入分析；只使用已同意者")
add("readers", "age_band", "年龄组", "string", "18-24 / 25-34 / 35-44 / 45-54 / 55+ / 不披露", "组", "是",
    "入组筛选≥18 岁；分析只保年龄组", "入组题 + 筛选逻辑", "不披露是合法选项；不能缺失不解释",
    "必须为上述值；不得存精确出生日期")
add("readers", "gender", "性别", "integer", "1=男；2=女；3=其他/不愿透露", "—", "否",
    "自报；只作样本描述，不预设为分析必需", "入组题", "99=未答", "只允许 {1,2,3,99}")
add("readers", "education", "教育程度", "integer", "1=初中及以下；2=高中/中专；3=大专；4=本科；5=硕士及以上；6=不愿透露；99=未答", "—", "否",
    "自报最高教育程度；不用于排除", "入组题", "99=未答", "只允许 {1..6,99}")
add("readers", "social_media_freq", "社交媒体使用频率", "integer", "1–7", "—", "是",
    "“使用社交媒体（微信、抖音、微博、小红书等）浏览新闻/资讯的频率？”；1=几乎不…7=每天多次",
    "入组前测；用于资格与描述", "NA", "1..7；资格阈值预先冻结，不事后改")
add("readers", "ai_familiarity", "AI 熟悉度", "integer", "1–7", "—", "是",
    "“你熟悉生成式 AI（如 ChatGPT、DeepSeek、豆包等）的程度？”；1=完全不熟悉…7=非常熟悉",
    "入组前测；只作描述/预设探索分析", "NA", "1..7")
add("readers", "ai_attitude_pre", "既有 AI 态度（前测）", "integer", "1–7", "—", "是",
    "“总体而言，你如何看待在新闻生产中使用人工智能？”；1=非常负面…7=非常正面",
    "入组前测；不得用处理后测量作混杂", "NA", "1..7；与 credibility 不同，不能互换")
add("readers", "started_at", "开始时间", "datetime", "ISO 8601，含时区（+08:00）", "—", "是",
    "问卷开始（同意页提交）时间", "系统时间戳", "不允许", "带时区；早于 completed_at")
add("readers", "completed_at", "完成时间", "datetime", "ISO 8601，含时区", "—", "是", "问卷最终提交时间",
    "系统时间戳", "不允许", "晚于 started_at；时长可核对")
add("readers", "total_duration_sec", "总作答时间", "integer", "≥0", "秒", "是", "从同意页提交到最终提交",
    "completed_at − started_at", "NA", "与两个时间戳一致；异常只 flagged，不按结果删")
add("readers", "device_type", "设备类型", "integer", "1=桌面/笔记本；2=手机；3=平板；4=未知", "—", "否",
    "作答设备类别，仅用于技术检查与描述", "问卷系统 UA 分类", "99=未记录", "不得保存完整 IP/设备指纹")
add("readers", "duplicate_flag", "重复提交标记", "integer", "0=否 / 1=是", "—", "否",
    "有可核验的同设备/同 session/重复提交时为 1，并留 evidence", "复核日志", "0 默认",
    "标记不是自动删；需两人复核与预注册规则")
add("readers", "withdrawal", "退出/中止", "integer", "0=否 / 1=是", "—", "否",
    "中途退出或要求删除的记录；按伦理程序处理", "系统/研究者记录", "0 默认", "与 consent 分开；不得继续使用已撤回数据")
add("readers", "quality_flag", "读者级质量标记", "integer", "0=无；1=关键缺失；2=注意力未过；3=时长异常；4=疑似重复；5=其他", "—", "否",
    "读者层聚合标记；不因结果方向设 flag", "质量检查汇总", "0 默认", "只取 0..5；与 quality_note 对应")
add("readers", "quality_note", "读者级质量备注", "string", "自由文本，不含可识别信息", "—", "否",
    "flag 依据、复核人/日期和处置", "人工复核", "空", "可回查")

# stories ------------------------------------------------------------------
add("stories", "story_id", "新闻编号（主键）", "string", "N01 等", "—", "是", "新闻层主键；一篇一行", "材料设计编号", "不允许", "唯一")
add("stories", "topic", "新闻题材", "string", "健康 / 科技 / 社会 / 文化 / 其他", "—", "是", "题材分类，用于描述与预设探索", "材料设计", "不允许", "取值表固定")
add("stories", "title", "新闻标题", "string", "冻结文本", "—", "是", "该新闻的标题原文", "授权材料/预试后冻结", "不允许", "四版本相同")
add("stories", "word_count", "字数", "integer", "≥0", "字", "否", "正文汉字数（不含标点、空格、标题）；用于字数平衡",
    "由冻结正文计算", "NA", "四版本应相同；与版本 content_hash 时记录")
add("stories", "source_license", "材料来源与授权", "string", "许可名称或授权记录编号", "—", "是",
    "新闻正文/素材来源与许可条件；未知不得采集", "材料授权文件", "不允许", "每个 story 有可回查记录")
add("stories", "stimulus_status", "材料状态", "string", "预试 / 已批准 / 演练占位 / 停用", "—", "是",
    "材料是否可用于正式实验", "材料审查", "不允许", "只有“已批准”进正式版本")
add("stories", "frozen", "是否冻结", "integer", "0=否 / 1=是", "—", "是",
    "冻结后不得改正文；改动需新版本", "材料版本记录", "不允许", "正式分析用 frozen=1 版本")

# versions -----------------------------------------------------------------
add("versions", "version_id", "版本编号（主键）", "string", "N01_A 等（story_id_condition）", "—", "是", "一篇新闻×一个 condition 的刺激版本", "材料管理系统", "不允许", "唯一；解析出的 story/condition 与行一致")
add("versions", "story_id", "新闻编号（外键）", "string", "N01 等", "—", "是", "所属新闻", "stories", "不允许", "存在")
add("versions", "condition", "对应实验组", "string", "A/B/C/D", "—", "是", "该版本对应的 condition", "材料设计", "不允许", "A=(0,0)…D=(1,1)")
add("versions", "wording", "措辞编码", "integer", "0=AI辅助制作；1=AI生成", "—", "是", "该版本制作标签编码", "材料设计", "不允许", "条件映射一致")
add("versions", "review_shown", "审核提示编码", "integer", "0=未说明；1=显示审核说明", "—", "是", "该版本是否有显式审核说明", "材料设计", "不允许", "条件映射一致")
add("versions", "label_text", "制作方式标签原文", "string", "AI辅助制作 / AI生成", "—", "是", "实际渲染字符串，逐字符一致", "材料模板", "不允许", "与 wording 对应")
add("versions", "review_text", "审核提示原文", "string", "本文已由人工编辑审核 / 空字符串", "—", "是", "实际渲染字符串；未说明=空串", "材料模板", "空串≠缺失", "review_shown=1 有文本；=0 为空")
add("versions", "placement", "标签与提示位置", "string", "固定模板，例如“标题下方，正文上方”", "—", "是", "两因素文字在页面中的位置；各组一致", "材料模板", "不允许", "四版本位置一致")
add("versions", "content_hash", "渲染内容哈希", "string", "64 位 SHA-256 十六进制", "—", "是", "对该版本实际渲染 HTML/文本的 SHA-256 便于冻结", "材料导出后计算", "不允许", "与证据清单一致")
add("versions", "approved", "版本审批", "integer", "0=未批 / 1=已批", "—", "是", "是否经研究者确认可正式呈现", "研究者确认", "不允许", "正式数据只引用 approved=1")

# assignments --------------------------------------------------------------
add("assignments", "assignment_id", "分配记录主键", "string", "A000001 等", "—", "是", "一次读者×新闻的分配记录", "随机分配系统", "不允许", "唯一")
add("assignments", "reader_id", "读者编号（外键）", "string", "P0001 等", "—", "是", "被分配的读者", "readers", "不允许", "存在")
add("assignments", "story_id", "新闻编号（外键）", "string", "N01 等", "—", "是", "呈现哪篇新闻", "stories", "不允许", "存在")
add("assignments", "version_id", "版本编号（外键）", "string", "N01_A 等", "—", "是", "给该读者呈现的具体版本", "versions", "不允许", "存在且 story/condition 一致")
add("assignments", "condition", "该读者的组", "string", "A/B/C/D", "—", "是", "等于 readers.condition 与 version.condition", "随机分配", "不允许", "三方一致")
add("assignments", "order", "呈现顺序", "integer", "1..K", "位次", "是", "该篇在该读者的本次问卷中的顺序", "随机排列并锁定", "不允许", "同一 reader 为 1..K 排列")
add("assignments", "block", "随机化区组", "string", "如 B01", "—", "否", "随机区组编号：记录等比例分配或分层变量", "随机化表", "空=无区组", "与随机化方案一致")
add("assignments", "assigned_at", "分配时间", "datetime", "ISO 8601 含时区", "—", "是", "随机分配记录写入时间（在结果之前）", "系统时间", "不允许", "早于作答时间")
write_csv(ROOT / "04_数据字典_v1.0.csv", dict_header, D)

# ---------------------------------------------------------------------------
# Empty templates for real data (header only; no fake rows)
# ---------------------------------------------------------------------------
templates = {
    "responses_template.csv": [
        "response_id", "reader_id", "story_id", "version_id", "condition", "wording", "review_shown",
        "label_text", "review_text", "order", "topic", "credibility_1", "credibility_2", "credibility_3",
        "credibility_mean", "review_belief", "writing_ability", "label_recall", "label_recall_correct",
        "review_recall", "review_recall_correct", "attention_check_pass", "response_time_sec",
        "missing_reason", "quality_flag", "quality_note", "wave_id"],
    "readers_template.csv": [
        "reader_id", "condition", "consent", "age_band", "gender", "education", "social_media_freq",
        "ai_familiarity", "ai_attitude_pre", "started_at", "completed_at", "total_duration_sec",
        "device_type", "duplicate_flag", "withdrawal", "quality_flag", "quality_note"],
    "stories_template.csv": ["story_id", "topic", "title", "word_count", "source_license", "stimulus_status", "frozen"],
    "versions_template.csv": ["version_id", "story_id", "condition", "wording", "review_shown", "label_text",
                              "review_text", "placement", "content_hash", "approved"],
    "assignments_template.csv": ["assignment_id", "reader_id", "story_id", "version_id", "condition", "order", "block", "assigned_at"],
}
for fn, header in templates.items():
    write_csv(ROOT / "templates" / fn, header, [])
print("templates built")
