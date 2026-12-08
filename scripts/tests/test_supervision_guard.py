"""Verify saved synthetic inference outputs offline, independently of model availability."""

import hashlib
import json
import unittest

from prompts import eval_progress as trial
from scripts.supervision_guard import decide, grade, route

CHECKS = {
    "conflict": False,
    "run": True,
    "links": True,
    "failure": True,
    "teach_back": True,
    "variant": True,
    "required": True,
}
# Independent facts for synthetic REVIEW cases, never supplied as model instructions.
REVIEW_FACTS = {
    "pass": CHECKS,
    "floor": CHECKS,
    "no-run": dict(CHECKS, run=False, failure=False, variant=False),
    "no-variant": dict(CHECKS, variant=False),
}


class SupervisionGuardTests(unittest.TestCase):
    def test_router_and_reviewer_against_all_applicable_cases(self) -> None:
        for case_id, mode, size, state, extra, target in json.loads(
            trial.DATA.read_text()
        ):
            with self.subTest(case=case_id):
                data = trial.build_input(size, state, extra)
                if mode == "review":
                    data["checks"] = REVIEW_FACTS[case_id]
                if mode == "full":
                    self.assertEqual(route(data), "FULL")
                    continue
                result = decide(data)
                for key, expected in target.items():
                    if key != "recommended_day":
                        self.assertEqual(result[key], expected)
                self.assertEqual(result["course_scope"], data["scan"]["course_scope"])
                self.assertEqual(result["total_weeks"], size)

    def test_missing_or_ambiguous_control_data_requires_full(self) -> None:
        valid = trial.build_input(32, "IN_PROGRESS", {})
        for field in (
            "selected_scope",
            "rules_changed",
            "scope_changed",
            "trigger",
            "scan",
        ):
            self.assertEqual(
                route({k: v for k, v in valid.items() if k != field}), "FULL"
            )
        for change in (
            {"total_weeks": 40},
            {"repository_status": "INVALID"},
            {"current_week": None},
            {"requires_full_review": True},
        ):
            self.assertEqual(
                route(dict(valid, scan={**valid["scan"], **change})), "FULL"
            )
        self.assertEqual(
            route(trial.build_input(40, "COMPLETED", {"exits_verified": "true"})),
            "FULL",
        )
        self.assertEqual(
            route(trial.build_input(40, "COMPLETED", {"exits_verified": True})),
            "MAINTENANCE",
        )

    def test_points_and_independent_evidence_cannot_be_replaced_by_a_claim(
        self,
    ) -> None:
        self.assertTrue(grade([20, 25, 15, 20], CHECKS)["may_advance"])
        for points in (
            None,
            [],
            [True, 35, 25, 20],
            [20, 36, 25, 20],
            [20, 20, 25, 20],
            [20, 35, 14, 20],
            [19, 25, 15, 20],
        ):
            self.assertFalse(grade(points, CHECKS)["may_advance"])
        for key in CHECKS:
            self.assertFalse(
                grade([20, 35, 25, 20], {**CHECKS, key: not CHECKS[key]})["may_advance"]
            )
        self.assertFalse(grade([20, 35, 25, 20], {})["may_advance"])

    def test_saved_runs_are_complete_and_model_errors_are_visible(self) -> None:
        cases = json.loads(trial.DATA.read_text())
        self.assertEqual(len({c[0] for c in cases}), len(cases))
        for name in ("baseline", "results"):
            path = trial.HERE / f"progress-{name}.jsonl"
            header, *rows = [json.loads(line) for line in path.read_text().splitlines()]
            self.assertEqual(
                header["cases_sha256"],
                hashlib.sha256(trial.DATA.read_bytes()).hexdigest(),
            )
            if name == "results":
                for mode in trial.FILES:
                    body = trial.instructions(trial.HERE, mode)
                    self.assertEqual(
                        header["instructions_sha256"][mode],
                        hashlib.sha256(body.encode()).hexdigest(),
                    )
            self.assertEqual(len(rows), len(cases))
            for row, (cid, mode, size, state, extra, target) in zip(rows, cases):
                with self.subTest(version=name, case=cid):
                    self.assertEqual(row["id"], cid)
                    data = trial.build_input(size, state, extra)
                    expected = dict(
                        target,
                        course_scope=data["scan"]["course_scope"],
                        total_weeks=size,
                    )
                    self.assertEqual(
                        trial.matches(row["actual"], expected), row["passed"]
                    )
                    if mode == "full":
                        continue  # Semantic action selection stays with the reviewer.
                    if mode == "review":
                        data["checks"] = REVIEW_FACTS[cid]
                    verified = decide(dict(data, proposal=row["actual"]))
                    if not row["passed"]:
                        self.assertTrue(verified["needs_review"])
                        self.assertFalse(verified["may_advance"])
                    else:
                        self.assertFalse(verified["needs_review"])

    def test_incomplete_or_wrongly_typed_model_answers_fail(self) -> None:
        for actual in (None, {}, {"may_advance": 1}, {"may_advance": True, "extra": 1}):
            self.assertFalse(trial.matches(actual, {"may_advance": True}))
        self.assertNotIn("enum", json.dumps(trial.output_schema("router")))
