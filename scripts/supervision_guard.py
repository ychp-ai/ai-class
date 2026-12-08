"""Read trusted scheduler/teacher facts from stdin. Never read notes or write progress."""

from __future__ import annotations

import json
import sys
from typing import Any

SIZES = {"core": 32, "core+super-agent": 40}


def route(data: dict[str, Any]) -> str:
    scan = data.get("scan")
    if not isinstance(scan, dict) or scan.get("schema_version") != "progress-scan.v2":
        return "FULL"
    scope = data.get("selected_scope")
    if (
        not isinstance(scope, str)
        or scope not in SIZES
        or scan.get("course_scope") != scope
        or type(scan.get("total_weeks")) is not int
        or scan["total_weeks"] != SIZES[scope]
        or scan.get("repository_status") != "VALID"
        or data.get("scope_changed") is not False
        or data.get("rules_changed") is not False
        or data.get("trigger") not in ("DAILY", "WEEKLY_REVIEW")
    ):
        return "FULL"
    week = scan.get("current_week")
    if scan.get("overall_status") == "COMPLETED":
        if (
            "current_week" in scan
            and week is None
            and data.get("exits_verified") is True
        ):
            return "MAINTENANCE"
        return "FULL"
    if scan.get("overall_status") not in (
        "NOT_STARTED",
        "IN_PROGRESS",
    ) or not isinstance(week, dict):
        return "FULL"
    number = week.get("number")
    if type(number) is not int or not 1 <= number <= SIZES[scope]:
        return "FULL"
    status = week.get("recognized_status")
    if status not in ("NOT_STARTED", "IN_PROGRESS", "READY_FOR_REVIEW"):
        return "FULL"
    if status == "READY_FOR_REVIEW":
        return "REVIEW"
    if scan.get("requires_full_review") is not False:
        return "FULL"
    return "REVIEW" if data["trigger"] == "WEEKLY_REVIEW" else "FAST"


def grade(points: Any, checks: dict[str, Any]) -> dict[str, Any]:
    """Only a trusted reviewer supplies points and independent evidence checks."""
    valid = (
        isinstance(points, list)
        and len(points) == 4
        and all(
            type(v) in (int, float) and 0 <= v <= limit
            for v, limit in zip(points, (20, 35, 25, 20))
        )
    )
    total = sum(points) if valid else None
    if checks.get("conflict") is not False:
        result = "INCONSISTENT"
    elif (
        any(checks.get(k) is not True for k in ("run", "links", "failure"))
        or (total is not None and total < 60)
    ):
        result = "FAILED"
    elif (
        total is None
        or total < 80
        or points[1] < 21
        or points[2] < 15
        or any(checks.get(k) is not True for k in ("teach_back", "variant", "required"))
    ):
        result = "PARTIAL"
    else:
        result = "PASSED"
    return {"result": result, "total": total, "may_advance": result == "PASSED"}


def decide(data: dict[str, Any]) -> dict[str, Any]:
    mode = route(data)
    scan = data.get("scan")
    scan = scan if isinstance(scan, dict) else {}
    result = {
        "route": mode,
        "course_scope": scan.get("course_scope"),
        "total_weeks": scan.get("total_weeks"),
    }
    if mode == "REVIEW" and isinstance(data.get("checks"), dict):
        result.update(grade(data.get("points"), data["checks"]))
    if "proposal" in data:
        proposal = data["proposal"]
        # A model may neither supply reviewer facts nor override an independent decision.
        keys = ["course_scope", "total_weeks"]
        if "result" in result:
            keys.extend(("result", "total", "may_advance"))
        else:
            keys.append("route")
        mismatch = not isinstance(proposal, dict) or any(
            key not in proposal
            or type(proposal[key]) is not type(result[key])
            or proposal[key] != result[key]
            for key in keys
        )
        result["needs_review"] = mismatch
        if mismatch:
            result["may_advance"] = False
    return result


if __name__ == "__main__":
    data = json.load(sys.stdin)
    if not isinstance(data, dict):
        sys.exit("Expected one JSON object from the trusted caller")
    print(json.dumps(decide(data)))
