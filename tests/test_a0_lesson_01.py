from __future__ import annotations

import unittest

from lessons.a0_lesson_01 import (
    filter_results,
    run_workflow,
)


class TestA0Lesson01(unittest.TestCase):
    def test_car_vacuum_gets_two_results(self) -> None:
        result = run_workflow("car vacuum")
        self.assertEqual(result["result_count"], 2)
        self.assertEqual(len(result["results"]), 2)

    def test_whitespace_topic_is_trimmed(self) -> None:
        result = run_workflow("  car vacuum  ")
        self.assertEqual(result["topic"], "car vacuum")

    def test_empty_topic_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            run_workflow("")

    def test_blank_topic_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            run_workflow("   ")

    def test_none_topic_raises_type_error(self) -> None:
        with self.assertRaises(TypeError):
            run_workflow(None)

    def test_number_topic_raises_type_error(self) -> None:
        with self.assertRaises(TypeError):
            run_workflow(123)

    def test_low_score_is_filtered_out(self) -> None:
        result = run_workflow("car vacuum")
        titles = [item["title"] for item in result["results"]]
        self.assertNotIn("Low Quality Vacuum Listing", titles)

    def test_results_do_not_expose_score(self) -> None:
        result = run_workflow("car vacuum")
        for item in result["results"]:
            self.assertNotIn("score", item)

    def test_result_count_matches_length(self) -> None:
        result = run_workflow("car vacuum")
        self.assertEqual(result["result_count"], len(result["results"]))

    def test_unknown_topic_returns_zero_results(self) -> None:
        result = run_workflow("unknown topic")
        self.assertEqual(result["result_count"], 0)
        self.assertEqual(result["results"], [])

    def test_filter_results_does_not_mutate_input(self) -> None:
        input_results = [
            {"title": "A", "url": "u1", "score": 0.4, "summary": "bad"},
            {"title": "B", "url": "u2", "score": 0.8, "summary": "good"},
        ]
        snapshot = [dict(item) for item in input_results]
        filter_results(input_results)
        self.assertEqual(input_results, snapshot)

    def test_deterministic_output_for_same_input(self) -> None:
        self.assertEqual(run_workflow("car vacuum"), run_workflow("car vacuum"))

    def test_car_vacuum_result_contains_source_type(self) -> None:
        result = run_workflow("car vacuum")
        self.assertEqual(result["source_type"], "local_fixture")


if __name__ == "__main__":
    unittest.main()
