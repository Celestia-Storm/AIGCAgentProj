#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a SYNTHETIC method-test fixture for the Stage-05 data schema.

This file creates FAKE responses. It is a pipeline / quality-check test fixture only.
It is not human-subject data and must never be used to test H1-H3.

Run:
    python build_synthetic_fixture.py
"""
from __future__ import annotations

import json
import math
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "synthetic"
OUT.mkdir(parents=True, exist_ok=True)
SEED = 20261225
rng = random.Random(SEED)

COND = {
    "A": {"wording": 0, "review_shown": 0, "label": "AI辅助制作", "review": ""},
    "B": {"wording": 1, "review_shown": 0, "label": "AI生成", "review": ""},
    "C": {"wording": 0, "review_shown": 1, "label": "AI辅助制作", "review": "本文已由人工编辑审核"},
    "D": {"wording": 1, "review_shown": 1, "label": "AI生成", "review": "本文已由人工编辑审核"},
}
TOPICS = {1: "健康", 2: "科技", 3: "社会", 4: "文化"}
STORY_IDS = [f"N{i:02d}" for i in range(1, 5)]
CONDITION_OF_READER = {}
ids = list(range(1, 97))
rng.shuffle(ids)
for j, c in enumerate(["A", "B", "C", "D"] * 24):
    CONDITION_OF_READER[f"P{ids[j]:04d}"] = c

# Versions: one row per story x condition.
versions = []
for sid in STORY_IDS:
    for c, cfg in COND.items():
        versions.append({
            "version_id": f"{sid}_{c}",
            "story_id": sid,
            "condition": c,
            "wording": cfg["wording"],
            "review_shown": cfg["review_shown"],
            "label_text": cfg["label"],
            "review_text": cfg["review"],
            "placement": "标题下方，正文上方",
            "content_hash": "SYNTHETIC-" + f"{sid}_{c}",
            "approved": 1,
        })
pd.DataFrame(versions).to_csv(OUT / "SYNTHETIC_versions.csv", index=False, encoding="utf-8-sig")

stories = []
for i, sid in enumerate(STORY_IDS, start=1):
    stories.append({
        "story_id": sid,
        "topic": TOPICS[i],
        "title": f"【合成演练】第{i}篇示例新闻",
        "word_count": 400 + 25 * i,
        "source_license": "SYNTHETIC_METHOD_TEST_NOT_REAL_STIMULUS",
        "stimulus_status": "演练占位，不是正式材料",
        "frozen": 0,
    })
pd.DataFrame(stories).to_csv(OUT / "SYNTHETIC_stories.csv", index=False, encoding="utf-8-sig")

readers = []
for n in range(1, 97):
    rid = f"P{n:04d}"
    c = CONDITION_OF_READER[rid]
    readers.append({
        "reader_id": rid,
        "condition": c,
        "age_band": rng.choice(["18-24", "25-34", "35-44", "45-54", "55+"]),
        "gender": rng.choice([1, 2, 3]),
        "education": rng.choice([1, 2, 3, 4, 5, 6]),
        "social_media_freq": rng.choice([4, 5, 6, 7]),
        "ai_familiarity": rng.choice([2, 3, 4, 5, 6]),
        "ai_attitude_pre": rng.choice([2, 3, 4, 5, 6]),
        "consent": 1,
        "started_at": "2026-12-25T14:00:00+08:00",
        "completed_at": "2026-12-25T14:22:00+08:00",
        "total_duration_sec": rng.randint(900, 1600),
        "device_type": rng.choice([1, 2, 3]),
        "duplicate_flag": 0,
        "withdrawal": 0,
        "quality_flag": 0,
        "notes": "SYNTHETIC_METHOD_TEST",
    })
pd.DataFrame(readers).to_csv(OUT / "SYNTHETIC_readers.csv", index=False, encoding="utf-8-sig")

# Deterministic expected effect structure for the *fake* screening values.
# These are arbitrary, not estimates from any study.
MUS = {"A": 4.7, "B": 4.1, "C": 4.8, "D": 4.6}

rows = []
ridx = 0
for n in range(1, 97):
    rid = f"P{n:04d}"
    c = CONDITION_OF_READER[rid]
    order = list(range(1, 5))
    rng.shuffle(order)
    for sid, pos in zip(STORY_IDS, order):
        ridx += 1
        response_id = f"R{ridx:06d}"
        latent = MUS[c] + rng.gauss(0, 0.7)
        vals = [max(1, min(7, int(round(latent + rng.gauss(0, 0.65))))) for _ in range(3)]
        cm = sum(vals) / 3
        if c in ("C", "D"):
            rb = max(1, min(7, int(round(4.7 + rng.gauss(0, 1.0)))))
        else:
            rb = max(1, min(7, int(round(3.9 + rng.gauss(0, 1.0)))))
        wa = max(1, min(7, int(round(4.4 + rng.gauss(0, 1.0)))))
        # Recall is mostly right; wrong answers are legitimate observations.
        correct_label = 1 if c in ("A", "C") else 2
        lr = correct_label if rng.random() < 0.9 else rng.choice([1, 2, 3, 4])
        rc_correct = 1 if c in ("C", "D") else 2
        rr = rc_correct if rng.random() < 0.8 else rng.choice([1, 2, 3])
        rows.append({
            "response_id": response_id,
            "reader_id": rid,
            "story_id": sid,
            "version_id": f"{sid}_{c}",
            "condition": c,
            "wording": COND[c]["wording"],
            "review_shown": COND[c]["review_shown"],
            "label_text": COND[c]["label"],
            "review_text": COND[c]["review"],
            "order": pos,
            "topic": TOPICS[int(sid[-2:])],
            "credibility_1": vals[0],
            "credibility_2": vals[1],
            "credibility_3": vals[2],
            "credibility_mean": round(cm, 6),
            "review_belief": rb,
            "writing_ability": wa,
            "label_recall": lr,
            "label_recall_correct": int(lr == correct_label),
            "review_recall": rr,
            "review_recall_correct": int(rr == rc_correct),
            "attention_check_pass": 1,
            "response_time_sec": rng.randint(35, 120),
            "missing_reason": 0,
            "quality_flag": 0,
            "quality_note": "SYNTHETIC_METHOD_TEST",
        })
clean = pd.DataFrame(rows)
clean.to_csv(OUT / "SYNTHETIC_responses_clean.csv", index=False, encoding="utf-8-sig")

# Deliberate faults, one per rule. Used ONLY to prove that the rules fire.
faulty = clean.copy()
# 1 response_id duplicate
faulty = pd.concat([faulty, faulty.iloc[[0]]], ignore_index=True)
# 2 condition code inconsistent with wording/review
faulty.loc[faulty["response_id"] == "R000005", "condition"] = "B"
# 3 out-of-range credibility item
faulty.loc[faulty["response_id"] == "R000010", "credibility_2"] = 8
# 4 item missing while mean present
faulty.loc[faulty["response_id"] == "R000015", "credibility_3"] = float("nan")
# 5 invalid label_recall code
faulty.loc[faulty["response_id"] == "R000020", "label_recall"] = 9
# 6 order not a permutation within a reader (repeat 1 and drop 4)
mask = faulty["reader_id"] == "P0002"
vals = faulty.loc[mask, "order"].tolist()
if len(vals) >= 4:
    faulty.loc[mask, "order"] = [1, 1, 2, 3]
# 7 unknown story_id (also version/story link will fail)
faulty.loc[faulty["response_id"] == "R000025", "story_id"] = "N99"
# 8 review_text missing while review_shown == 1
faulty.loc[faulty["response_id"] == "R000030", "review_text"] = ""
# 9 recall-correct derived field inconsistent with recall answer
faulty.loc[faulty["response_id"] == "R000035", "label_recall_correct"] = 1 - int(faulty.loc[faulty["response_id"] == "R000035", "label_recall_correct"].iloc[0])
# 10 credibility_mean not equal to mean of its three items
faulty.loc[faulty["response_id"] == "R000040", "credibility_mean"] = 6.5
faulty.to_csv(OUT / "SYNTHETIC_responses_faulty.csv", index=False, encoding="utf-8-sig")

manifest = {
    "data_origin": "SYNTHETIC_METHOD_TEST",
    "warning": "扫描演练用模拟数据；不是人类受试者数据；不得用于任何假设检验或结论。",
    "seed": SEED,
    "readers": len(readers),
    "stories": len(stories),
    "conditions_per_reader": {"A": 24, "B": 24, "C": 24, "D": 24},
    "clean_rows": int(len(clean)),
    "faulty_rows": int(len(faulty)),
    "created": "2026-12-25",
    "files": sorted(p.name for p in OUT.glob("SYNTHETIC_*")),
}
(OUT / "SYNTHETIC_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
(OUT / "README_SYNTHETIC.md").write_text(
    "# 合成方法测试数据（不是研究数据）\n\n"
    "本目录下所有 `SYNTHETIC_*` 文件都是 2026-12-25 用固定随机种子生成的**假数据**，"
    "仅用于检查数据字典的字段约束与质量检查脚本能否运行。\n\n"
    "**不得把这些行当作参与者、新闻刺激或研究结果**；"
    "不得用它们检验 H1–H3，不得进入正式建模，不得放入正式数据版本。\n\n"
    f"- 生成脚本：`scripts/build_synthetic_fixture.py`\n"
    f"- 随机种子：{SEED}\n"
    "- 设计：96 名合成“读者”，24 人/条件；4 篇合成“新闻”；96×4=384 行。\n"
    "- `SYNTHETIC_responses_faulty.csv` 在 clean 版本上故意注入 10 类错误，"
    "供质量检查脚本验证报警是否正常。\n",
    encoding="utf-8",
)
print("wrote synthetic fixture:", len(clean), "clean rows,", len(faulty), "faulty rows ->", OUT)
