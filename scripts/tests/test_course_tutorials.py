"""Regression checks for lesson-specific teaching content (no model calls)."""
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

    def test_all_weeks_remain_seven_days(self):
        lessons = course.parse_lessons()
        self.assertEqual(set(lessons), set(range(1, 41)))
        for week in lessons:
            self.assertEqual(len(lessons[week]), 7)


if __name__ == "__main__":
    unittest.main()
