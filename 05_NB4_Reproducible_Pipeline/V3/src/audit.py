"""Deterministic data-readiness audit of the observed MINEDU cohort summary."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import random
import statistics

SEEDS = (0, 1, 2, 3, 42)
FIELDS = ("year", "source_rows", "other_level_rows", "unresolved_rows",
          "candidate_rows", "prior_grade_rows", "strict_history_rows",
          "partition", "reserved_rows")
PARTITIONS = {2018:"development", 2019:"development", 2020:"development",
              2021:"embargo", 2022:"validation", 2023:"embargo",
              2024:"test", 2025:"censored"}
# Current scientific status is not an access grant or an outcome definition.
FEATURES = ("grado_t", "grado_t_1", "meses_reportados_t_1")
TARGET = "interrupcion_validada"
STATUS = "BLOCKED_NO_VALIDATED_OUTCOME"

def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def load_rows(path):
    with open(path, encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames or []) != FIELDS:
            raise ValueError("Unexpected aggregate schema")
        rows = []
        for row in reader:
            rows.append({k: row[k] if k == "partition" else int(row[k]) for k in FIELDS})
    if sorted(r["year"] for r in rows) != list(PARTITIONS):
        raise ValueError("Expected exactly one row per cohort, 2018–2025")
    for r in rows:
        if any(r[k] < 0 for k in FIELDS if k not in ("year", "partition")):
            raise ValueError("Negative count")
        n = r["candidate_rows"]
        # The source independently rounds counts to the nearest thousand.
        if abs(r["source_rows"] - r["other_level_rows"] - r["unresolved_rows"] - n) > 2000:
            raise ValueError("Cohort balance exceeds rounding tolerance")
        if n <= 0 or any(r[k] > n for k in ("prior_grade_rows", "strict_history_rows", "reserved_rows")):
            raise ValueError("Invalid cohort denominator")
        if r["partition"] != PARTITIONS[r["year"]]:
            raise ValueError("Unexpected temporal partition")
        if r["partition"] in ("embargo", "censored") and r["reserved_rows"]:
            raise ValueError("Embargoed or censored cohort allocated to modeling")
    return rows

def main(seed=42, data_path="data/cohort_summary.csv", expected_sha=None):
    if seed not in SEEDS:
        raise ValueError("Unsupported seed")
    digest = sha256(data_path)
    if expected_sha is not None and digest != expected_sha:
        raise ValueError("Input fingerprint mismatch")
    rows = load_rows(data_path)
    # Shuffle with the declared seed to verify order-independent aggregation.
    # No sampling or model fitting: all eight observed cohort summaries are used.
    random.seed(seed)
    random.shuffle(rows)
    n = sum(r["candidate_rows"] for r in rows)
    s = sum(r["strict_history_rows"] for r in rows)
    prior = sum(r["prior_grade_rows"] for r in rows)
    return {
        "seed": seed, "data_sha256": digest, "cohorts": len(rows),
        "candidate_rows_rounded_sum": n,
        "strict_history_rows_rounded_sum": s,
        "strict_history_coverage_pct": round(100*s/n, 6),
        "prior_grade_coverage_pct": round(100*prior/n, 6),
        "scope": "observed_cohort_aggregate_audit",
        "training_status": STATUS
    }

def summarize(runs):
    if sorted(r["seed"] for r in runs) != sorted(SEEDS):
        raise ValueError("Expected five distinct seeds")
    if len({r["data_sha256"] for r in runs}) != 1:
        raise ValueError("Input changed between runs")
    metrics = ("strict_history_coverage_pct", "prior_grade_coverage_pct")
    return {k: {"mean": statistics.mean(r[k] for r in runs),
                "sd": statistics.stdev(r[k] for r in runs)}
            for k in metrics}

def fit_model(*args, **kwargs):
    raise PermissionError("No validated school-interruption outcome or approved supervised dataset")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--data", default="data/cohort_summary.csv")
    p.add_argument("--expected-sha")
    a = p.parse_args()
    print(json.dumps(main(a.seed, a.data, a.expected_sha), sort_keys=True))
