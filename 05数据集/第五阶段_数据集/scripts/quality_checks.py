#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stage-05 quality checks.

Two independent inputs are supported:
  1) --altay-dir : the public Altay & Gilardi (2024) Study 1 OSF clean files
  2) --synthetic-dir : our clearly labelled SYNTHETIC method-test fixture

Usage (from the project root):
  python 第五阶段_数据集/scripts/quality_checks.py \
      --altay-dir "_site/downloads/a4y7s/Study 1/Data and Stats/Clean data" \
      --synthetic-dir "第五阶段_数据集/synthetic" \
      --out-dir "第五阶段_数据集/checks"

It writes JSON files and prints a compact summary. No network access is needed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd

ALLOWED_RECALL = {1, 2, 3, 4, 99}
CONDITION_MAP = {(0, 0): "A", (1, 0): "B", (0, 1): "C", (1, 1): "D"}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def check(name: str, status: bool, n: int = 0, detail: str = "", level: str = "fail"):
    """level is the status used when the boolean test is False (fail or warn)."""
    ok = bool(status)
    st = "pass" if ok else level
    return {"name": name, "status": st, "n_violations": int(n), "detail": detail}


def altay_checks(folder: Path):
    wide = pd.read_excel(folder / "data_wide_clean.xlsx")
    long = pd.read_excel(folder / "data_long_clean.xlsx")
    files = []
    for nm in ("data_wide_clean.xlsx", "data_long_clean.xlsx"):
        p = folder / nm
        files.append({"file": nm, "bytes": p.stat().st_size, "sha256": sha256_file(p)})

    checks = []
    checks.append(check("wide rows = one row per participant", wide["PROLIFIC_PID"].is_unique,
                        int(wide["PROLIFIC_PID"].duplicated().sum()),
                        f"{len(wide)} rows, {wide['PROLIFIC_PID'].nunique()} unique PROLIFIC_PID"))
    checks.append(check("wide and long cover the same participant IDs",
                        set(wide["PROLIFIC_PID"]) == set(long["PROLIFIC_PID"]),
                        len(set(wide["PROLIFIC_PID"]) ^ set(long["PROLIFIC_PID"]))))
    per_reader = long.groupby("PROLIFIC_PID").size()
    checks.append(check("every participant has 16 long rows",
                        bool((per_reader == 16).all()),
                        int((per_reader != 16).sum()),
                        f"rows/participant min={int(per_reader.min())}, max={int(per_reader.max())}"))
    key = ["PROLIFIC_PID", "Set", "News_number", "True_False", "DV"]
    checks.append(check("unique key (participant, Set, News_number, True_False, DV)",
                        not long.duplicated(subset=key).any(),
                        int(long.duplicated(subset=key).sum()),
                        f"{len(long)} rows, {long.drop_duplicates(subset=key).shape[0]} unique key values"))
    naive = long.duplicated(subset=["PROLIFIC_PID", "News_number", "DV"]).sum()
    checks.append(check("naive key without True_False would wrongly flag rows (WARNING, not a defect)",
                        False, int(naive),
                        "Do NOT de-duplicate on participant+news+DV: each news has a True and a False version.",
                        level="warn"))

    dv_by_person = long.groupby("PROLIFIC_PID")["DV"].nunique()
    checks.append(check("one DV (Accuracy or Sharing) per participant", bool((dv_by_person == 1).all()),
                        int((dv_by_person != 1).sum()),
                        "Accuracy participants=%d; Sharing participants=%d" % (
                            (long.groupby("PROLIFIC_PID")["DV"].first() == "Accuracy").sum(),
                            (long.groupby("PROLIFIC_PID")["DV"].first() == "Sharing").sum())))
    set_by_person = long.groupby("PROLIFIC_PID")["Set"].nunique()
    checks.append(check("one Set (A or B) per participant", bool((set_by_person == 1).all()),
                        int((set_by_person != 1).sum())))
    news = long.groupby(["PROLIFIC_PID", "DV", "True_False"])["News_number"].nunique()
    checks.append(check("8 news numbers x 2 truth values per participant/DV", bool((news == 8).all()),
                        int((news != 8).sum())))
    checks.append(check("Ratings has no missing values", long["Ratings"].isna().sum() == 0,
                        int(long["Ratings"].isna().sum())))
    bad_rating = ((pd.to_numeric(long["Ratings"], errors="coerce").dropna() % 1) != 0).sum()
    checks.append(check("Ratings are integers in [1, 6]",
                        long["Ratings"].min() == 1 and long["Ratings"].max() == 6 and bad_rating == 0,
                        int(long["Ratings"].isna().sum() + bad_rating),
                        f"min={long['Ratings'].min()}, max={long['Ratings'].max()}"))
    checks.append(check("Ratings distribution is a 1-6 scale (observed categories)",
                        sorted(long["Ratings"].dropna().unique().tolist()) == [1, 2, 3, 4, 5, 6], 0))

    missing = {c: int(wide[c].isna().sum()) for c in wide.columns if wide[c].isna().any()}
    checks.append(check("missingness in WIDE table is limited to Age", set(missing) == {"Age"},
                        int(wide["Age"].isna().sum()),
                        f"wide missing={missing}; Age missing %= {wide['Age'].isna().mean()*100:.2f}"))
    checks.append(check("Age is inside a plausible adult range", int(((wide["Age"] < 18) | (wide["Age"] > 100)).sum()) == 0,
                        int(((wide["Age"] < 18) | (wide["Age"] > 100)).sum()),
                        "Age=0 count=%d; Age<18 count=%d; max=%s" % (
                            int((wide["Age"] == 0).sum()), int((wide["Age"] < 18).sum()), wide["Age"].max()),
                        level="warn"))
    cond_counts = wide["Condition"].value_counts().sort_index().to_dict()
    checks.append(check("five Condition levels present (not our 2x2)", len(cond_counts) == 5, 0,
                        str(cond_counts)))

    summary = {"pass": sum(1 for c in checks if c["status"] == "pass"),
               "warn": sum(1 for c in checks if c["status"] == "warn"),
               "fail": sum(1 for c in checks if c["status"] == "fail")}
    return {
        "dataset": "Altay & Gilardi (2024) Study 1, cleaned OSF data (external, not project primary data)",
        "osf_node": "a4y7s", "accessed": "2026-12-25",
        "files": files,
        "shapes": {"wide": list(wide.shape), "long": list(long.shape)},
        "counts": {
            "wide_participants": int(wide["PROLIFIC_PID"].nunique()),
            "long_rows": int(len(long)),
            "condition_wide": {str(k): int(v) for k, v in cond_counts.items()},
            "dv_participants": {str(k): int(v) for k, v in
                                long.groupby("PROLIFIC_PID")["DV"].first().value_counts().items()},
            "rating_range": [int(long["Ratings"].min()), int(long["Ratings"].max())],
            "age_missing_wide": int(wide["Age"].isna().sum()),
            "age_zero": int((wide["Age"] == 0).sum()),
        },
        "checks": checks,
        "summary": summary,
        "note": ("Structural checks pass for the public clean files. Age=0 and missing Age are flagged as "
                 "anomalies for follow-up, not silently changed. This dataset cannot test Q04: its "
                 "conditions are not our wording x review 2x2."),
    }


def load_synthetic(folder: Path):
    return (
        pd.read_csv(folder / "SYNTHETIC_responses_clean.csv"),
        pd.read_csv(folder / "SYNTHETIC_responses_faulty.csv"),
        pd.read_csv(folder / "SYNTHETIC_readers.csv"),
        pd.read_csv(folder / "SYNTHETIC_versions.csv"),
        pd.read_csv(folder / "SYNTHETIC_stories.csv"),
    )


def numeric_out_of_range(series):
    x = pd.to_numeric(series, errors="coerce")
    return x.notna() & ~x.isin([1, 2, 3, 4, 5, 6, 7])


def run_response_checks(df: pd.DataFrame, readers: pd.DataFrame, versions: pd.DataFrame, stories: pd.DataFrame):
    res = []
    res.append(check("response_id unique", df["response_id"].is_unique,
                     int(df["response_id"].duplicated().sum()),
                     "duplicated response_id examples: " + str(df.loc[df["response_id"].duplicated(), "response_id"].head(3).tolist())))
    res.append(check("one response per reader x story",
                     not df.duplicated(subset=["reader_id", "story_id"]).any(),
                     int(df.duplicated(subset=["reader_id", "story_id"]).sum())))
    cond_expected = [CONDITION_MAP.get((int(w), int(r)), None) for w, r in zip(df["wording"], df["review_shown"])]
    mismatch = df["condition"].ne(pd.Series(cond_expected, index=df.index)).sum()
    res.append(check("condition equals lookup of (wording, review_shown)", mismatch == 0,
                     int(mismatch), "expected map: A=(0,0), B=(1,0), C=(0,1), D=(1,1)"))
    reader_mix = df.groupby("reader_id")["condition"].nunique()
    res.append(check("each reader sees only one condition", (reader_mix == 1).all(),
                     int((reader_mix != 1).sum())))
    res.append(check("all four conditions present", set(df["condition"]) == {"A", "B", "C", "D"},
                     len(set(df["condition"]) ^ {"A", "B", "C", "D"})))
    counts = df.groupby("condition").size().to_dict()
    res.append(check("responses allocated across four conditions (not necessarily equal)",
                     len(counts) == 4, 0, str(counts)))
    story_c = df.groupby(["story_id", "condition"]).size().unstack(fill_value=0)
    missing_cells = int((story_c == 0).sum().sum())
    res.append(check("every story appears in all four conditions", missing_cells == 0, missing_cells,
                     f"stories={df['story_id'].nunique()}; cells zero={missing_cells}"))
    ord_ok = True
    for _, g in df.groupby("reader_id"):
        ord_ok &= sorted(g["order"].astype(int).tolist()) == list(range(1, len(g) + 1))
    res.append(check("order is a 1..K permutation within each reader", ord_ok,
                     0 if ord_ok else sum(1 for _, g in df.groupby("reader_id")
                                          if sorted(g["order"].astype(int).tolist()) != list(range(1, len(g) + 1)))))
    bad_item = numeric_out_of_range(df["credibility_1"]).sum() + numeric_out_of_range(df["credibility_2"]).sum() + numeric_out_of_range(df["credibility_3"]).sum()
    res.append(check("credibility_1..3 in 1..7", bad_item == 0, int(bad_item)))
    missing_item = df[["credibility_1", "credibility_2", "credibility_3"]].isna().any(axis=1).sum()
    res.append(check("credibility items are complete", missing_item == 0, int(missing_item)))
    calc = df[["credibility_1", "credibility_2", "credibility_3"]].mean(axis=1)
    diff = (pd.to_numeric(df["credibility_mean"], errors="coerce") - calc).abs()
    mismatch_mean = int((diff > 0.001).sum())
    res.append(check("credibility_mean equals mean of all three items", mismatch_mean == 0, mismatch_mean,
                     "tolerance=0.001; examples: " + str(df.loc[diff > 0.001, "response_id"].head(3).tolist())))
    orphan_mean = int((df[["credibility_1", "credibility_2", "credibility_3"]].isna().any(axis=1) & df["credibility_mean"].notna()).sum())
    res.append(check("no credibility_mean when an item is missing", orphan_mean == 0, orphan_mean))
    res.append(check("label_recall uses allowed codes {1,2,3,4,99}",
                     df["label_recall"].isin(ALLOWED_RECALL).all(),
                     int((~df["label_recall"].isin(ALLOWED_RECALL)).sum())))
    exp_correct = ((df["wording"] == 0) & (df["label_recall"] == 1)) | ((df["wording"] == 1) & (df["label_recall"] == 2))
    rc_mismatch = int((df["label_recall_correct"].astype(int) != exp_correct.astype(int)).sum())
    res.append(check("label_recall_correct equals mapping from wording x recall", rc_mismatch == 0, rc_mismatch))
    res.append(check("review_text present exactly when review_shown==1",
                     (((df["review_shown"] == 1) & (df["review_text"].fillna("") == "本文已由人工编辑审核")) |
                      ((df["review_shown"] == 0) & (df["review_text"].isna() | (df["review_text"].fillna("") == "")))).all(),
                     int((~(((df["review_shown"] == 1) & (df["review_text"].fillna("") == "本文已由人工编辑审核")) |
                              ((df["review_shown"] == 0) & (df["review_text"].isna() | (df["review_text"].fillna("") == ""))))).sum())))
    res.append(check("label_text matches wording",
                     (((df["wording"] == 0) & (df["label_text"] == "AI辅助制作")) |
                      ((df["wording"] == 1) & (df["label_text"] == "AI生成"))).all(),
                     int((~(((df["wording"] == 0) & (df["label_text"] == "AI辅助制作")) |
                              ((df["wording"] == 1) & (df["label_text"] == "AI生成")))).sum())))
    unknown_story = (~df["story_id"].isin(stories["story_id"])).sum()
    res.append(check("story_id exists in stories table", unknown_story == 0, int(unknown_story)))
    vv = versions.set_index("version_id")
    bad_version = int((~df["version_id"].isin(vv.index)).sum())
    res.append(check("version_id exists in versions table", bad_version == 0, bad_version))
    m = df.merge(vv.reset_index(), on="version_id", how="left", suffixes=("", "_v"))
    vv_bad = ((m["story_id"] != m["story_id_v"]) | (m["condition"] != m["condition_v"])).sum()
    res.append(check("response story/condition agree with version table", vv_bad == 0, int(vv_bad)))
    res.append(check("reader_id exists in readers table", (~df["reader_id"].isin(readers["reader_id"])).sum() == 0,
                     int((~df["reader_id"].isin(readers["reader_id"])).sum())))
    rmerge = df.merge(readers[["reader_id", "condition"]], on="reader_id", how="left", suffixes=("", "_read"))
    res.append(check("response condition agrees with reader assignment", (rmerge["condition"] == rmerge["condition_read"]).all(),
                     int((rmerge["condition"] != rmerge["condition_read"]).sum())))
    res.append(check("missing_reason in {0,1,2,3,4,5,99}", df["missing_reason"].isin([0, 1, 2, 3, 4, 5, 99]).all(),
                     int((~df["missing_reason"].isin([0, 1, 2, 3, 4, 5, 99])).sum())))
    res.append(check("quality_flag in {0,1,2,3,4,5}", df["quality_flag"].isin([0, 1, 2, 3, 4, 5]).all(),
                     int((~df["quality_flag"].isin([0, 1, 2, 3, 4, 5])).sum())))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--altay-dir", default="")
    ap.add_argument("--synthetic-dir", default="")
    ap.add_argument("--out-dir", default=str(Path(__file__).resolve().parent.parent / "checks"))
    args = ap.parse_args()
    out = Path(args.out_dir); out.mkdir(parents=True, exist_ok=True)

    if args.altay_dir:
        d = Path(args.altay_dir)
        rep = altay_checks(d)
        fp = out / "altay_gilardi_study1_quality.json"
        fp.write_text(json.dumps(rep, ensure_ascii=False, indent=2), encoding="utf-8")
        print("ALTAY shape", rep["shapes"], "summary:", rep["summary"],
              "warn/fail:", [c["name"] for c in rep["checks"] if c["status"] in ("warn", "fail")])

    if args.synthetic_dir:
        d = Path(args.synthetic_dir)
        clean, faulty, readers, versions, stories = load_synthetic(d)
        report = {
            "data_origin": "SYNTHETIC_METHOD_TEST — NOT HUMAN-SUBJECT DATA",
            "clean": {"rows": len(clean),
                      "checks": run_response_checks(clean, readers, versions, stories)},
            "faulty": {"rows": len(faulty),
                       "checks": run_response_checks(faulty, readers, versions, stories)},
        }
        fp = out / "synthetic_method_test_quality.json"
        fp.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        for label in ("clean", "faulty"):
            bad = [c for c in report[label]["checks"] if c["status"] == "fail"]
            print(label, "fail count:", len(bad))
            for c in bad:
                print("  ", c["name"], "n=", c["n_violations"])


if __name__ == "__main__":
    main()
