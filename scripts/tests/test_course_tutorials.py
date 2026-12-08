"""Regression checks for lesson-specific teaching content (no model calls)."""
import ast
import re
import unittest

from scripts import generate_course_tutorials as course


class MeasurementLessonTests(unittest.TestCase):
    def test_measurement_lesson_is_specific_and_preserves_learning_work(self):
        lesson = course.parse_lessons()[1][5]
        text = course.render_lesson(lesson, course.WEEK_GUIDES[1], 6)
        for expected in ("perf_counter", "首个非空文本增量", "usage", "unknown", "至少 5 次", "price_checked_at", "取消", "首包", "NotImplementedError"):
            self.assertIn(expected, text)
        self.assertNotIn("Tokenizer summary", text)
        self.assertNotIn('result = {"observed": input_data', text)

    def test_user_trial_lesson_has_feedback_regression_not_generic_code(self):
        lesson = course.parse_lessons()[16][5]
        text = course.render_lesson(lesson, course.WEEK_GUIDES[16], 6)
        for expected in ("真实/模拟", "人工纠正", "放弃", "冻结留出集", "case_id"):
            self.assertIn(expected, text)
        self.assertNotIn('result = {"observed": input_data', text)

    def test_experiment_skeletons_are_reachable_and_do_not_answer_exams(self) -> None:
        lessons = course.parse_lessons()
        labs = (course.STAGES_DIR.parent / "12-engineering-labs.md").read_text()
        covered = set()
        for week in (12, 13, 15, 19, 20, 36):
            text = course.render_week(week, lessons[week])
            for lesson in lessons[week]:
                lab = course.EXPERIMENTS.get(lesson.task)
                if lab is None:
                    continue
                covered.add(lesson.task)
                self.assertIn(lab.skeleton, text)
                self.assertIn("NotImplementedError", lab.skeleton)
                ast.parse(lab.skeleton)
                self.assertIn(lab.anchor, labs.lower().replace(" ", "-"))
        self.assertEqual(covered, set(course.EXPERIMENTS))
        exam = course.render_reinforcement_lesson(36, lessons[36][-1], 7)
        self.assertNotIn("NotImplementedError", exam)
        self.assertIn("不预给实现答案", exam)

    def test_extra_days_and_gates_are_separate_from_original_schedule(self) -> None:
        labs = (course.STAGES_DIR.parent / "12-engineering-labs.md").read_text()
        ids = re.findall(r"^\| ([RECMSV]\d+) \|", labs, re.MULTILINE)
        self.assertEqual(ids, [f"{letter}{i}" for letter, n in zip("RECMSV", [3, 2, 3, 4, 2, 7])
                               for i in range(1, n + 1)])
        for week, marker in ((12, "R1"), (13, "R3"), (15, "E1"), (19, "C1"),
                             (20, "P"), (36, "M1")):
            req = course.REPO_ROOT / "deliverables" / f"week-{week:02d}" / "README.md"
            self.assertIn(f"[{marker}", req.read_text())
            self.assertIn("12-engineering-labs.md", req.read_text())

    def test_all_weeks_remain_seven_days(self):
        lessons = course.parse_lessons()
        self.assertEqual(set(lessons), set(range(1, 41)))
        for week in lessons:
            self.assertEqual(len(lessons[week]), 7)


if __name__ == "__main__":
    unittest.main()
