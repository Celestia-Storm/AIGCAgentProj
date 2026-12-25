# 来源访问与核验日志

**核验日期** 2026-12-25（Asia/Shanghai）  
**工具** Python 3.12.14 · urllib/ssl · pandas 3.0.1 · openpyxl 3.1.5  
**原则** 只记录实际访问过的页面/接口与返回状态；不把论文声称、搜索摘要或“看到文件名”写成已取得数据。

---

## 0. 网站第 5 阶段任务说明（用于定义本阶段产出）

- 课程网站项目 `https://43.155.0.180/` 登录账号 2026216019（学生项目）。
- 通过网站 JSON 接口读取：`/api/catalog` 的 `stages` 中 `id=datasets`（`order=5`、`name=数据集`、`short=数据集`、`files=["数据集来源链接或访问说明"]`）与 `/api/projects/065eda51d255444d840bbd5d1ec37b73` 的 `state.records`。
- `stageOrder` 的 `number=5`、`id=datasets` 对应 `state.records` 索引 3（该记录当时 `status=new`，空）；前四个阶段在索引 0、1、2、4（`needs`/`reading`/`review`/`discovery`），已完成。
- **这些是任务说明，不是数据。** 登录凭据和 cookie 未写入本包；访问结束后已删除工作区的 `_site/session.json`、`_site/cookies.txt`、`_site/api/api_session.json`，且不在过程归档中。

## 1. Altay 与 Gilardi（2024）Study 1：OSF `a4y7s`

| 项目 | 实际记录 |
|---|---|
| 论文所给数据链接 | `https://osf.io/a4y7s/?view_only=b0961e720d7b4046bf275039119cdec3` |
| OSF API 节点 | `https://api.osf.io/v2/nodes/a4y7s/` → HTTP 200；title **GenAI labels**；created 2023-08-22T08:40:32Z；modified 2024-03-27T20:43:13Z；public=true |
| 文件清单 | `https://api.osf.io/v2/nodes/a4y7s/files/osfstorage/?page[size]=100&view_only=…` → 递归列出 **174 个文件/文件夹条目**（含 Materials/Pictures、Pre-registration.pdf、Data and Stats/clean/Raw 等） |
| 实际下载 1 | `Study 1/Data and Stats/Clean data/data_wide_clean.xlsx` → 285,193 B；SHA-256 `3e2f71eec91dae23709f4cbb8302efc95909821f7346762d52670d3da7d9db5e` |
| 实际下载 2 | `Study 1/Data and Stats/Clean data/data_long_clean.xlsx` → 3,310,404 B；SHA-256 `d3ebeece917a7c00b7e3fa8226cf1a0cac79519acf5e2752fdd1395b232a01c4` |
| 读取方式 | 本地 pandas `read_excel`（未改原文件） |
| 实际检查 | [scripts/quality_checks.py](../scripts/quality_checks.py) → [checks/altay_gilardi_study1_quality.json](../checks/altay_gilardi_study1_quality.json)：12 pass / 2 warn / 0 fail |
| 主要结果 | wide 1971×31，long 31,536×32；每人16行；正确唯一键含 `True_False` 后 0 重复（若少了 `True_False` 会得到 15,768 个假重复）；`Ratings` 1–6 整数无缺失；Age 缺失10人（0.51%）；Age=0 1 人（警告） |
| 许可 | OSF API 未返回明确 license 字段；只作本地方法核验，不再分发；引用时按原文/OSF 规则 |
| 结论 | 可以用于方法/质检演练；**不能**检验 Q04（不是 2×2 wording×review，无 review_belief/writing_ability） |

相关原文：Altay & Gilardi (2024) PNAS Nexus 3(10) pgae403；论文数据声明给出上述 OSF 链接。  
**没有**把 altay 的 raw/qualitrics 全部下载；只下载了这两个已清理文件。

## 2. Wittenberg 等（2025）OSF `f8gqp`

| 项目 | 实际记录 |
|---|---|
| 数据声明来源 | PMC 文章 PMC12166545 的 Data Availability：OSF `https://osf.io/f8gqp/`；DOI `10.17605/OSF.IO/F8GQP` |
| OSF API 节点 | `https://api.osf.io/v2/nodes/f8gqp/` → title **Labeling AI-Generated Media Online**；created 2023-10-18T18:09:07Z；modified 2025-04-15T02:59:40Z；public=true；license 字段 API 未返回 |
| 文件清单 | `https://api.osf.io/v2/nodes/f8gqp/files/osfstorage/` → 递归 **272 个条目**（preanalysis_plan、replication_materials、stimuli、survey files 等） |
| 实际下载 | `replication_materials/readme.txt` → 9,545 B；文档头写 "Date: April 14, 2025"；说明 rep_files.zip 内 s1_cleaned.rds、s2_cleaned.rds、s1_preprocess.rds 等 |
| 只列未下 | `replication_materials/rep_files.zip` → **1,052,020,319 B**；未下载、未打开 |
| 结论 | 只能记为“可访问但未取得数据本体”；未作任何质量结论 |

## 3. Wang 与 Zou（2026）：文内声明 Zenodo，本次不可达

| 项目 | 实际记录 |
|---|---|
| 论文 | `https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1899451/full`；页面可读（约 1.5 MB HTML）；在线 2026-11-09；Front. Psychol. 17:1899451；DOI `10.3389/fpsyg.2026.1899451` |
| 文内 Data availability 原文要点 | “De-identified quantitative analytical data and reproducibility materials are publicly available in Zenodo at: https://doi.org/10.5281/zenodo.22692719 …” |
| 实际检查 1 | `https://doi.org/10.5281/zenodo.22692719` → **HTTP 404 / DOI Not Found**（2026-12-25） |
| 实际检查 2 | `https://zenodo.org/api/records/22692719` → 404；`https://zenodo.org/api/records?q=22692719` → hits.total=0 |
| 状态 | **声明公开但本次不可达；未取得任何文件** |
| 设计参照（来自 Stage 4 已核对） | Study 1：同一中文新闻视频前“AI参与说明×人工审核说明”四组；结果 PNQ，非本研究的单篇文字新闻可信度；不是 AI辅助制作 vs AI生成 的措辞 |
| 结论 | 只作设计参照；不得写“已下载/已检查其数据” |

## 4. Hai（2026）：需向作者申请，未申请

- 论文：`https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1992187/full`，Front. Psychol. 17:1992187，在线 2026-11-09。
- Data availability： “The raw data supporting the conclusions of this article will be made available by the authors, without undue reservation.”
- 实际：2026-12-25 读取论文页，未联系作者、未取得文件。记为**需申请**。

## 5. Carney、Riveros 与 Tully（2026）：ResearchBox #4288

- `https://researchbox.org/4288` → HTTP 200，HTML 约 97 KB；“ResearchBox #4288 - 'Made With AI'”。
- 文件清单（页面可见）：`Study 1.csv.zip` 78 Mb、`study1-data.csv.zip` 83 Mb、`study1-descriptions.csv.zip` 50 Mb、`study2a-data.csv` 275 Kb、`study2b-data.csv` 191 Kb、`study2c-data.csv.zip` 59 Mb 等；还有 code/材料文件。
- 实际：只读页面/文件清单，**未下载**；不进入 Q04（原全局 SPEC 的平台互动方向 Q3，第三阶段已暂缓）。

## 6. 其它已读的上游文件（不是数据来源）

- `/api/catalog`、`/api/projects/…`：读取网站第 5 阶段任务说明与前四个阶段项目状态（2026-12-25）。
- 本地前四阶段文件：`AIGCAgentProj下载/AIGCAgentProj-HEAD/` 下 `SPEC.md`、01 需求报告、02 文献阅读报告/证据卡、03 综述/比较表、04 科学问题卡/验证方案与记录/SPEC/任务说明书等；日期/版本见 [02_数据集阶段报告](../02_数据集阶段报告_v1.0.md) 第 02 节。
- 这些是文献/任务材料；文献数值不作为本项目实测结果。

## 7. 合成方法测试夹具（本项目生成，不是外部来源）

- [scripts/build_synthetic_fixture.py](../scripts/build_synthetic_fixture.py)：seed 20261225；96 合成读者 × 4 合成新闻 = 384 行 clean，另 385 行 faulty（在 clean 上注入 10 类错误）。
- 只用于 [scripts/quality_checks.py](../scripts/quality_checks.py) 测试；结果 [checks/synthetic_method_test_quality.json](../checks/synthetic_method_test_quality.json)：clean 23 项全过、faulty 16 项失败信号。
- 文件名与 manifest 均标 `SYNTHETIC_METHOD_TEST`；**不得用于任何 H1–H3 检验**。

## 8. 本次没有做的事（防止被误读）

- 没有下载 Wittenberg 的 1.05 GB zip，也没有读取其 RDS 数据；
- 没有访问/取得 Wang & Zou 的 Zenodo 数据（DOI 不可解析）；
- 没有联系 Hai 作者，也没有取得 Hai 的数据；
- 没有下载 Carney 的 ResearchBox 数据；
- 没有采集任何本项目参与者数据，没有预试、没有伦理审批；
- 没有对任何外部数据做效应检验；没有把外部数据合并为本项目数据；
- 没有向网站提交本阶段（未点击 submit）；提交字段稿只供你确认后使用。
## 9. v1.1 来源扩充核查（2026-12-25 追加）

- 因 v1.0 仅 7 条来源，另用 OSF API 题名过滤（`AI labels`、`AI disclosure`、`AI-generated news`、`labeling AI` 等）与 DataCite API 扩查；新增 19 条（列表与逐项状态见 [03_数据集资源清单_v1.1.csv](../03_数据集资源清单_v1.1.csv)，说明见 [14_数据来源扩充说明_v1.1.md](../14_数据来源扩充说明_v1.1.md)）。
- 新增 13 个 OSF 项目只读 node 元数据 / contributors / 顶层文件清单：bw2dh、vu89h、nrwb8、987v6、4qe5j、rvxgn、a3n47、xb9qk、v8tc9、83fbq、d8ykc、zusxj、bvtym；快照见 [additional_sources_scan_20261225.json](additional_sources_scan_20261225.json)。
- 新增 DataCite 元数据查询：`10.17632/jbz47s39x3`（Mendeley, CC BY 4.0）、`10.5281/zenodo.23404362`（YSocial, CC BY 4.0）、`10.5281/zenodo.22229008`（XinhuaNewsInt, CC BY-NC 4.0）、`10.5281/zenodo.24182584`（CNED, 描述同前，疑同数据另一记录，未重复计数）。
- 没有下载这 19 条的新数据；没有做质量结论或效应检验；它们都不满足 Q04 的 wording×review 四组设计。

## 10. 误建 D 盘目录的修正（2026-12-25）

- 更早为修复工作区 Windows 权限，`diagnose-windows-sandbox-acl` 的 `-Out` 曾误指向 `D:\AI-driven-acl-recovery`（在工作区之外）。
- 该文件夹已移动到 `D:\AI-driven\_归档\权限修复记录\`，D 盘根目录下不再有该项目自建文件夹；之后只在工作区 `D:\AI-driven` 内工作。
