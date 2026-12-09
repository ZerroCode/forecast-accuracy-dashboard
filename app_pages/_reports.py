"""Read one published dashboard snapshot and reuse it until the source file changes."""
from __future__ import annotations

import json
import math
from datetime import datetime
from functools import lru_cache
from pathlib import Path

REPORTS_ROOT = Path(__file__).resolve().parents[1] / "data/verification"
REPORT_LABELS = {"daily": "Daily report", "market": "Market-open report"}


def _valid_group(group: dict) -> bool:
    if not isinstance(group, dict):
        return False
    if not all(isinstance(group.get(key), str) for key in ("station_id", "cohort", "outcome_source")):
        return False
    if group.get("metric") not in ("high", "low") or type(group.get("common_cases")) is not int or group["common_cases"] < 0:
        return False
    dates = group.get("distinct_dates")
    if dates is not None and (type(dates) is not int or dates < 0):
        return False
    if group.get("status") == "insufficient_common_history":
        return True
    metrics = group.get("metrics")
    if group.get("status") != "scored" or not isinstance(metrics, list) or not metrics:
        return False
    for row in metrics:
        if not isinstance(row, dict) or not isinstance(row.get("provider"), str):
            return False
        for key in ("mae_f", "bias_f", "within_2f"):
            value = row.get(key)
            if type(value) not in (float, int) or not math.isfinite(value):
                return False
        if row["mae_f"] < 0 or not 0 <= row["within_2f"] <= 1:
            return False
        within_one = row.get("within_1f")
        if within_one is not None and (type(within_one) not in (float, int) or not 0 <= within_one <= 1):
            return False
        cases = row.get("n")
        if cases is not None and (type(cases) is not int or cases < 0):
            return False
    return True


@lru_cache(maxsize=4)
def _read(path: Path, mtime_ns: int) -> tuple[datetime, dict]:
    """Cache parsed files across reruns. Callers treat the report as read-only."""
    report = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(report, dict) or report.get("schema_version") != 1:
        raise ValueError("Unsupported report format")
    timestamp = datetime.fromisoformat(report["generated_at_utc"])
    if timestamp.tzinfo is None:
        raise ValueError("Missing publication time zone")
    if path.name == "accuracy.json":
        for key in ("minimum_distinct_dates", "comparison_tolerance_seconds"):
            if key in report and (type(report[key]) is not int or report[key] < 0):
                raise ValueError("Invalid comparison threshold")
        ranking_states = ("available", "insufficient_common_history", "blocked_by_unreadable_archive")
        if report.get("status") not in ("partial", "complete") or report.get("ranking_status") not in ranking_states:
            raise ValueError("Invalid ranking status")
        excluded = report.get("excluded_providers")
        if not isinstance(excluded, list) or not all(isinstance(p, str) for p in excluded):
            raise ValueError("Invalid provider roster")
        groups = report.get("groups")
        if not isinstance(groups, list) or not all(map(_valid_group, groups)):
            raise ValueError("Invalid accuracy groups")
    else:
        for key in ("snapshots", "runs", "archive_problems"):
            if not isinstance(report.get(key), list) or not all(isinstance(r, dict) for r in report[key]):
                raise ValueError("Invalid health report")
    return timestamp, report


def latest_report(name: str, root: Path = REPORTS_ROOT) -> tuple[str | None, dict | None, list[str]]:
    """Select a single readable snapshot by publication time. Daily wins ties."""
    latest_time = None
    kind = report = None
    unavailable = []
    for workflow in REPORT_LABELS:
        path = root / workflow / name
        try:
            timestamp, candidate = _read(path, path.stat().st_mtime_ns)
        except (OSError, ValueError, KeyError, TypeError):
            unavailable.append(workflow)
            continue
        if latest_time is None or timestamp > latest_time:
            latest_time, kind, report = timestamp, workflow, candidate
    return kind, report, unavailable
