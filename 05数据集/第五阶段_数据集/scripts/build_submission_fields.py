#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write the copy-paste website submission fields and validate their lengths."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent

objective = ("承接第四阶段Q04（同一中文新闻的“AI辅助制作／AI生成”措辞×人工审核提示四组设计），"
             "核查数据来源、版本与访问状态，完成第五阶段数据集SPEC、数据资源清单、数据字典、"
             "实际质量检查、使用与划分方案和适用性判断。本项目主数据尚未采集（0行），"
             "现有公开数据不能直接检验H1—H3。")

tool = ("DeepSeek Harness 对话助手；Python 3.12.14 / pandas 3.0.1 / openpyxl 3.1.5；"
        "OSF API；网页检索与论文原文核验（2026-12-25）")

conversation = """AI 协作记录摘要（2026-12-25）

用户要求：基于前四个阶段的工作和课程网站第五阶段的任务说明，写第五阶段（数据集）的产出，越详细越好，可以先写 SPEC，后续自行安排。

AI 读取：网站第5阶段 datasets 说明（阶段目标：建立与研究目标相关的数据集清单，明确来源、版本、字段及质量条件；任务：数据资源清单、数据字典、实际质量检查、使用与划分方案、来源说明）；第四阶段 Q04（四组、d0/d1/I、H1–H3、尚无读者数据）；第三阶段综述、第二阶段证据与第一阶段需求。

AI 执行：
① 把 Q04 翻成数据需求与5张表字段（responses / readers / stories / versions / assignments，69个字段）及缺失码、派生规则；
② 检索并核验 OSF a4y7s、OSF f8gqp、Zenodo DOI、ResearchBox #4288 等来源；
③ 下载并实际检查 Altay & Gilardi (2024) Study 1 清理数据：wide 1971×31、long 31,536×32；12项通过、2项警告、0项失败；指出需含 True_False 的唯一键（否则误报15,768重复）、Age缺失10人及Age=0一人；
④ 读了 Wittenberg 等 readme（9,545 B），未下载 1.05 GB 主包，未作数据结论；
⑤ 确认 Wang & Zou 文内 Zenodo DOI 404、Hai 需向作者申请、Carney 等页面可看但未下载；
⑥ 生成明确标注 SYNTHETIC 的方法测试夹具：clean 384行（23项检查全过）、faulty 385行（按注入错误触发16项失败信号），只测试脚本；
⑦ 写数据集 SPEC、数据字典、资源清单、使用与划分方案、质量检查报告、适用性判断、测量题项与操纵文本、网站提交字段稿。

边界：没有采集人类数据，没有预试、没有伦理审批，没有检验 H1–H3；没有把外部数据、文献数字或合成数据当作本项目结果；没有向网站提交。下一步需研究者确认并经伦理、材料授权、预算确认后采集主数据。"""

output = """第五阶段“数据集”产出已完成（2026-12-25）：①《数据集阶段 SPEC》v1.0；②《数据集资源清单》v1.0（7项来源，记录链接、版本、状态、许可与边界）；③《数据字典》v1.0（5张表、69个字段：responses/readers/stories/versions/assignments，含编码、单位、缺失码与派生规则）；④《数据使用与划分方案》v1.0；⑤《数据质量检查报告》v1.0；⑥《数据适用性判断》v1.0；⑦测量题项与操纵文本、待确认事项及网站提交字段稿。

实际检查：Altay & Gilardi (2024) Study 1公开清理数据（OSF a4y7s）已下载——wide 1971×31、long 31,536×32；每人16行；唯一键需含True_False才有0重复（只用reader×news×DV会误报15,768重复）；Ratings为1–6整数且无缺失；Age缺失10人（0.51%）、Age=0有1人（警告，待回查）；共12项通过、2项警告、0项失败。Wittenberg等(2025)只下载readme（9,545B），1.05GB主包未下载；Wang & Zou(2026)文内Zenodo DOI（10.5281/zenodo.22692719）返回404，未取得；Hai(2026)需向作者申请；Carney等ResearchBox #4288页面可见但未下载。合成方法测试夹具：clean 384行23项检查全过；故意注入错误的385行触发16项失败信号（明标SYNTHETIC，不是研究数据）。

当前缺口：本项目主数据0行、未采集；伦理、材料授权、预试、样本量/预算未确认。H1–H3均未检验，不能报告支持/反驳。已给适用性判据A-01至A-06；下一步按方案取得主数据并通过检查后再交第六阶段建模。"""

dataset_sources = """第五阶段“数据集来源链接或访问说明”｜截至2026-12-25，均按该日实际访问状态记录；未取得的数据不填写统计结果。

一、本项目主数据集（DS-05-01，拟建；唯一可用于检验Q04的数据）
来源：本项目拟开展的四组阅读实验。对象为年满18岁、有社交媒体使用经验的中文读者；读者随机分到A–D，阅读多篇中文文字新闻。设计：wording（AI辅助制作／AI生成）× review_shown（未说明／“本文已由人工编辑审核”）；主结果为credibility_1..3的均值（1–7分），机制项review_belief、writing_ability，另测label_recall、review_recall。
状态：未取得、0行；未招募、未预试；伦理审批、材料授权、预算和样本量未确认。访问说明：数据集尚未生成，无公开链接或DOI；采集后拟存项目受限目录 research/data/primary/v1.0/，公开仓库与DOI待伦理与知情同意允许后另建。未取得前不得以外部数据或合成数据替代。

二、Altay & Gilardi (2024) Study 1清理数据——已下载并实际检查（仅外部方法／质量检查，不能检验Q04）
链接：https://osf.io/a4y7s/?view_only=b0961e720d7b4046bf275039119cdec3 （OSF节点a4y7s；论文DOI:10.1093/pnasnexus/pgae403）。版本：OSF节点创建2023-08-22、修改2024-03-27；2026-12-25访问。
已下载：Study 1/Data and Stats/Clean data/data_wide_clean.xlsx（285,193 B；SHA-256 3e2f71eec91dae23709f4cbb8302efc95909821f7346762d52670d3da7d9db5e）；data_long_clean.xlsx（3,310,404 B；SHA-256 d3ebeece917a7c00b7e3fa8226cf1a0cac79519acf5e2752fdd1395b232a01c4）。
样本与结构：wide 1971行×31列、long 31,536行×32列；1971名参与者，每人16行；DV为Accuracy 987人／Sharing 984人；Condition五类（Control/Correct/FalseLabel/Missing/Noise）。检查结果：唯一键（PROLIFIC_PID、Set、News_number、True_False、DV）31,536行0重复；Ratings无缺失、为整数1–6；Age缺10人（0.51%）、Age=0一人（警告，未改值）；12项通过、2项警告、0项失败。
许可与边界：公开OSF项目；OSF API未返回明确license，仅本地方法核验，不再分发。它不是Q04的2×2：无“AI辅助制作 vs AI生成”措辞对照、无独立人工审核提示、无review_belief/writing_ability；不能用于H1–H3，不能与主数据合并。

三、Wittenberg等(2025) Labeling AI-generated media online——可访问、未取得数据本体
https://osf.io/f8gqp/ （DOI 10.17605/OSF.IO/F8GQP）；OSF节点修改2025-04-15；readme标注2025-04-14。2026-12-25读取replication_materials/readme.txt（9,545 B），其列出s1_cleaned.rds、s2_cleaned.rds、s1_data.csv、s2_data.csv等；rep_files.zip（1,052,020,319 B）只在文件清单中，未下载、未检查，不作质量结论。公开OSF项目，API未返回明确license；只登记为候选方法参照；不是Q04四组。

四、Wang & Zou (2026)——声明公开但本次不可达
论文：https://doi.org/10.3389/fpsyg.2026.1899451 （Frontiers in Psychology, 17, 1899451；在线2026-11-09）。文内Data availability称数据在 https://doi.org/10.5281/zenodo.22692719 。2026-12-25实测：doi.org返回404 Not Found；Zenodo API record 404、按ID搜索0条。未取得任何文件。其Study 1是同一中文新闻视频前的“AI参与说明×审核说明”四组、结果PNQ，仅作设计参照；不是文字新闻、不是AI辅助制作／生成措辞、不是单篇可信度，不能作为我们的数据。

五、Hai (2026)——需向作者申请，未取得
https://doi.org/10.3389/fpsyg.2026.1992187 ；论文Data availability称raw data可由作者提供（“available by the authors, without undue reservation”）。2026-12-25未联系、未取得；中文读者、AI生成标签vs无标签，只作情境参照。

六、Carney、Riveros与Tully (2026) Made With AI——页面可访问、未下载
https://researchbox.org/4288 ；页面列出Study 1.csv.zip（78 MB）、study1-data.csv.zip（83 MB）、study1-descriptions.csv.zip（50 MB）等。未下载。属于原全局SPEC的平台互动方向（Q3，第三阶段已暂缓），不是Q04读者四组数据，不进入本轮。

七、合成方法测试夹具（非研究数据）
本地 synthetic/：固定种子20261225，96名合成“读者”×4篇合成“新闻”=384行clean，另385行faulty；clean的23项检查全过、faulty触发16项失败信号。它只用于测试质量检查脚本；文件名与manifest均标SYNTHETIC_METHOD_TEST，不是参与者数据，不得检验H1–H3。

附：详细数据字典（5表69字段）、质量检查报告与适用性判断见同批《第五阶段_数据集》包；数据字典中已写字段、编码、单位、缺失码与派生规则。"""

extra_sources_text = """八、来源清单 v1.1 扩充（2026-12-25，针对“来源太少”补查；均为可访问但本轮未下载，不作质量结论）
原 v1.0 的 7 条仍有效；新核查 19 条，清单共 26 条。
AI标签/披露与可信度、信任相关的 OSF 项目（13 项）：Toff & Simon https://osf.io/bw2dh/（复现数据 CSV 1.11MB）；Huh等 https://osf.io/vu89h/（Data_AI-News.sav）；Purcell & Jakesch https://osf.io/nrwb8/；Pawelczyk https://osf.io/987v6/；Nguyen https://osf.io/4qe5j/（原始Excel+码本+R）；Cui & Wu https://osf.io/rvxgn/；Liu https://osf.io/a3n47/；Zhou https://osf.io/xb9qk/；Yang https://osf.io/v8tc9/；Long https://osf.io/83fbq/；Liu https://osf.io/d8ykc/；Kourtesis等 https://osf.io/zusxj/；Peloquin-Skulski等 https://osf.io/bvtym/。
其他：Mendeley DOI 10.17632/jbz47s39x3（CC BY 4.0，韩国1000人调查）；YSocial Zenodo 10.5281/zenodo.23404362（CC BY 4.0，visible/hidden AI labels）；XinhuaNewsInt Zenodo 10.5281/zenodo.22229008（CC BY-NC 4.0，549,479篇新闻互动）；CNED Zenodo 10.5281/zenodo.24182584（描述与XinhuaNewsInt相同，疑同数据另一版本，勿重复计数）；THUCNews http://thuctc.thunlp.org/（仅候选刺激文本，1.56GB，学术/非商业需核）；CLUE TNEWS https://www.cluebenchmarks.com/（许可unknown，未核清前勿用）。
所有新增均未发现满足 Q04 的“同文两种措辞×独立审核四组”设计；不能替代主数据。详见 14_数据来源扩充说明_v1.1.md。"""

dataset_sources = dataset_sources.replace(
    "附：详细数据字典（5表69字段）",
    extra_sources_text + "\n\n附：详细数据字典（5表69字段）",
)

output = output.replace(
    "②《数据集资源清单》v1.0（7项来源，记录链接、版本、状态、许可与边界）",
    "②《数据集资源清单》v1.1（26项来源：原7项+新核查19项；新19项只核元数据/文件清单、未下载；链接、版本、状态、许可与边界）",
)

fields = {
    "objective": objective,
    "tool": tool,
    "conversationText": conversation,
    "output": output,
    "datasetSources": dataset_sources,
}
limits = {"objective": 300, "tool": 200, "conversationText": 100000, "output": 12000, "datasetSources": 12000}
lens = {k: len(v) for k, v in fields.items()}
for k, v in lens.items():
    assert v <= limits[k], (k, v, limits[k])
json.dump({"limits": limits, "lengths": lens, "fields": fields}, open(ROOT / "08_字段文本与长度.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

md = f"""# 网站第五阶段提交字段填写稿（v1.0）

**网站阶段**：第 5 阶段 `datasets`「数据集」  
**读取/编制日期**：2026-12-25  
**用途**：把下面各段原样粘贴到网站对应的输入框。**我没有替你点击“提交草稿”或“提交新版本”。**  
**文件**：`08_网站第五阶段提交字段填写稿_v1.0.md`；同目录 `08_字段文本与长度.json` 有机器可读的长度校验。

> 网站当前字段上限（从页面脚本核实）：本轮任务目标 `f-objective` **300 字**；工具 `f-tool` **200 字**；对话正文 **100,000 字**；阶段结果 `f-output` **12,000 字**；数据集来源 `datasetSources` **12,000 字**。以下长度的校验值在最后。

---

## 0. 建议的操作顺序

1. 进入网站第 5 阶段「数据集」。
2. 在「本阶段输入 SPEC / SPEC 管理」处上传 **`01_数据集阶段_SPEC_v1.0.md`**（这是本阶段 SPEC，不是数据集文件本身）。
3. 把下面 **1. 本轮任务目标** 粘贴到「01 任务与输入 → 本轮任务目标」（≤300字）。
4. 把 **2. 使用的工具与模型** 粘贴到「02 工具与对话记录 → 使用的工具与模型」。
5. 把 **3. 对话正文** 粘贴到「对话正文」；对话分享链接可留空。也可把「4. 阶段结果」和「5. 数据集来源」一并核对。
6. 在「03 数据集来源与说明」填入 **5. 数据集来源链接或访问说明**（这是该阶段的**必交项**）；在「阶段结果说明」填入 **4. 阶段结果说明**。
7. 按你的实际情况填 `minutes`（本阶段人工投入，含核验和返工）、`waitMinutes`、`timeSource`。**不要照抄前几阶段的 100 分钟**，也不要把我们的用时当作你已投入的工时。
8. 勾选 `selfcheck` 前先确认你确实核对过实际产出与主要来源；本稿所有“未执行”都如实写了。
9. 若还提供「任务与输入附件（选填）」，可把主报告/数据字典/质量报告/适用性判断作为附件；数据集阶段网页不提供产出附件上传（以 `datasetSources` 文本框为主），**无需上传任何数据集文件**（本阶段本来也没有取得主数据）。

---

## 1. 本轮任务目标（粘贴到 `f-objective`；{len(objective)} 字，上限 300）

```text
{objective}
```

---

## 2. 使用的工具与模型（粘贴到 `f-tool`；{len(tool)} 字，上限 200）

```text
{tool}
```

> `noAI` 不勾选（确实使用了 AI）。若你另外做了人工核验，可以在对话记录中说明你本人确认的内容；工具字段只写实际用的。

---

## 3. 对话正文（粘贴到 `f-conversation-text`；{len(conversation)} 字，上限 100,000）

这是本次工作的**协作记录摘要**（按前几阶段“AI 协作记录摘要”的惯例）。网站还允许填分享链接；没有链接就把这段贴正文。

```text
{conversation}
```

---

## 4. 阶段结果说明（粘贴到 `f-output`；{len(output)} 字，上限 12,000）

```text
{output}
```

---

## 5. 数据集来源链接或访问说明（粘贴到 `datasetSources`；{len(dataset_sources)} 字，上限 12,000）

**这是第 5 阶段的核心必交字段。** 下面的文字已经按“来源—状态—版本—许可—能不能用”写明，读者不打开附件也能核对。

```text
{dataset_sources}
```

---

## 6. 网站第 5 阶段任务说明（读取到的原文要点，供核对）

来源：2026-12-25 通过课程网站项目接口/页面脚本读取 `stageOrder` 中 `id=datasets`、`number=5` 的「数据集」。原文如下（不改写）：

- **阶段描述**：把研究所需的数据整理为可理解、可检查、可复用的材料，说明数据能支持什么分析，以及仍缺少哪些条件。
- **阶段目标**：建立与研究目标相关的数据集清单，明确来源、版本、字段及质量条件。
- **产出类型**：数据集来源链接或访问说明。

**要点（points）**：

1. 数据与任务匹配：说明观测对象、变量、样本规模和采集条件，判断数据覆盖范围是否适合拟研究的问题。
2. 来源与证据用途：区分原始观测、文献摘录、清洗派生数据和仿真数据；用于提出假设的材料不自动构成独立验证证据。
3. 数据质量与处理：检查缺失、重复、异常、单位和取值范围；清洗须有依据，保留原始数据与处理过程。
4. 划分与泄漏：区分训练、校准、验证与测试用途；预处理只在训练部分拟合，时间序列按时间关系设计验证。
5. 版本与使用边界：记录数据来源、许可、版本或哈希及处理步骤；资源链接、实际取得的数据和已检查的数据分别说明。

**实践任务（tasks）**：

1. 建立数据资源清单，记录来源与访问方式、版本、使用条件、研究用途和实际获取状态；暂未取得的数据列为待办。
2. 为已取得的数据制作数据字典，解释字段、单位、样本对象与规模、采集或生成条件，并标明原始数据和派生数据的关系。
3. 实际检查缺失值、重复项、异常值和条件不一致等问题，保存检查结果、处理依据及清洗脚本或操作记录。
4. 提出与数据类型相符的使用与划分方案，标明假设生成、训练或校准、验证或测试用途，检查重叠与泄漏风险。
5. 在来源栏填写数据集官网、仓库、网盘链接、DOI 或访问申请方式，说明版本与使用条件，无需上传数据集文件；后续来源或版本变化时更新记录。

### 逐项对照（为什么本阶段这样交付）

| 网站任务 | 对应交付/位置 | 是否真做 |
|---|---|---:|
| 1 数据资源清单 | 03_数据集资源清单_v1.1.csv（26项，含获取状态；v1.0 的7项保留作初版）；本稿第5段 | 是 |
| 2 数据字典 | 04_数据字典_v1.0.csv（5表69字段）；09_测量题项；本稿第4-5段 | 是（主数据为计划） |
| 3 实际质量检查 | 06_数据质量检查报告；scripts/quality_checks.py；checks/两个JSON | Altay外部数据+合成夹具已执行；主数据只有计划 |
| 4 使用与划分 | 05_数据使用与划分方案_v1.0.md | 方案是；无数据可划 |
| 5 来源说明 | 本稿第5段（datasetSources） | 是 |

---

## 7. 网站其他字段怎么填

| 字段 | 建议 | 备注 |
|---|---|---|
| 本轮任务目标 | 用第 1 段（{len(objective)} 字） | 已≤300 |
| 使用的工具与模型 | 用第 2 段 | 已≤200 |
| 对话分享链接 | 留空 | 用第 3 段对话正文即可 |
| 对话正文 | 用第 3 段 | 与真实交互一致；可自行补上你的提问 |
| 阶段结果说明（`f-output`） | 用第 4 段 | 已≤12000 |
| 数据集来源链接或访问说明（`datasetSources`） | 用第 5 段 | 已≤12000；**必交** |
| 人工投入 `minutes` | 按你的实际记录填 | 不要把本稿生成时间说成人工投入；前四阶段 100 分钟/阶段只是前例 |
| 机器等待 `waitMinutes` | 按实际 | 没有就 0/留空 |
| 用时来源 `timeSource` | 如“工作日志” | 只有你真记了才填；否则写“未记录”或按 UI 要求填 |
| 是否使用 AI `noAI` | 不勾 | 使用过 AI |
| 与传统方法对比 | 不勾 | 没有可核验的对照；不要编 baseline |
| 自查 `selfcheck` | 核对后勾 | 本稿如实区分了已做/计划/未做 |

**本稿长度校验**（字符数，含中文标点；来自 `08_字段文本与长度.json`）：

- objective = {len(objective)}（上限 300）
- tool = {len(tool)}（上限 200）
- conversationText = {len(conversation)}（上限 100000）
- output = {len(output)}（上限 12000）
- datasetSources = {len(dataset_sources)}（上限 12000）

---

## 8. 提交前请再看一遍的事实边界

- 本阶段**没有**人类数据、预试、伦理批准、招募；主数据 **0 行**。
- H1–H3 **未检验**，不能写成“得到支持”“不显著”或“等效”。
- Altay 数据的 1971 人 / 31,536 行/12通过2警告0失败是**外部数据**，不是我们的样本；不能检验 Q04。
- 合成 384 行是**SYNTHETIC**，不是参与者数据。
- Wang 与 Zou 的 Zenodo 链接是**原文声明**，我们 2026-12-25 实际打了返回 404；要写成“声明公开但未取得”，不能写“已取得”。
- 没有提交网站；是否需要提交/补交由你确认。
"""

(ROOT / "08_网站第五阶段提交字段填写稿_v1.0.md").write_text(md, encoding="utf-8")
print("lengths:", lens)
print("wrote", ROOT / "08_网站第五阶段提交字段填写稿_v1.0.md")
