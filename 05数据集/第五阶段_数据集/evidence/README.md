# evidence/ · 取证记录

| 文件 | 说明 |
|---|---|
| [source_access_log.md](source_access_log.md) | 2026-12-25 实际访问过的来源、URL、返回状态、下载内容、失败记录（Altay OSF a4y7s / Wittenberg OSF f8gqp / Wang & Zou Zenodo / Hai / ResearchBox #4288） |
| [external_files_hashes.csv](external_files_hashes.csv) | 已下载的外部文件字节数与 SHA-256（two Altay clean xlsx + Wittenberg readme） |
| [website_stage5_requirement_snapshot.json](website_stage5_requirement_snapshot.json) | 2026-12-25 课程网站第5阶段 `datasets` 的任务说明、字段上限与本学生阶段状态（`new/version0`、各输入长度 0）快照；无登录凭据 |
| [additional_sources_scan_20261225.json](additional_sources_scan_20261225.json) | 2026-12-25 为扩充来源而抓取的 13 个新增 OSF 项目的 title/contributors/created-modified/顶层文件清单（只核元数据，未下载数据） |
| [SHA256SUMS.txt](SHA256SUMS.txt) | 本交付包所有文件（除本清单自身）的 SHA-256，供完整性核对 |

**说明**：

- 外部原数据文件已移入过程归档 `D:\AI-driven\_归档\第五阶段_过程归档_v1.0.zip` 的 `过程文件/_site/downloads/`（Altay 两个 xlsx；Wittenberg 只有一个 readme），**没有**放进本交付包，避免把它们误认成本项目数据；链接和哈希在本目录可查。登录会话 cookie 已删除、不在归档中。
- 本交付包里的 `synthetic/SYNTHETIC_*` 是假数据（方法测试），不是证据。
- 来源扩充的原始 OSF 扫描记录另存在工作区 `_归档/additional_sources/`；本目录仅放供交付包使用的 JSON 快照（[14_数据来源扩充说明](../14_数据来源扩充说明_v1.1.md)）。
- 哈希行格式为 `<sha256>  <相对路径>`，可用 `sha256sum -c`（类 Unix）或在 PowerShell 中用 `Get-FileHash` 对照。
- 任何“拿到文件但未检查”的记录在本目录中明确写“未下载/未取得”，不要解读成“可复现”。 
