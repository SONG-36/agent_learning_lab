from __future__ import annotations

import json
import unittest

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage
from pydantic import ValidationError

from lessons.a1_lesson_02 import (
    SummaryResult,
    build_structured_messages,
    parse_json_object,
    run_structured_summary,
    validate_summary_payload,
)


class FakeChatModel:
    def __init__(self, output: str) -> None:
        self.output = output
        self.call_count = 0
        self.last_messages: list[BaseMessage] = []

    def invoke(self, messages: list[BaseMessage]) -> AIMessage:
        self.call_count += 1
        self.last_messages = list(messages)
        return AIMessage(content=self.output)


class TestA1Lesson02(unittest.TestCase):
    def test_build_structured_messages_shape(self) -> None:
        messages = build_structured_messages("abc")
        self.assertEqual(len(messages), 2)

    def test_build_structured_messages_order(self) -> None:
        messages = build_structured_messages("abc")
        self.assertIsInstance(messages[0], SystemMessage)
        self.assertIsInstance(messages[1], HumanMessage)

    def test_system_message_includes_json_object_requirement(self) -> None:
        messages = build_structured_messages("abc")
        self.assertIn("只返回一个 JSON 对象", messages[0].content)

    def test_system_message_includes_summary_language_and_zh(self) -> None:
        messages = build_structured_messages("abc")
        content = messages[0].content
        self.assertIn("summary", content)
        self.assertIn("language", content)
        self.assertIn("zh", content)

    def test_human_message_contains_cleaned_source_text(self) -> None:
        messages = build_structured_messages("  abc  ")
        self.assertIn("abc", messages[1].content)
        self.assertNotIn("  abc  ", messages[1].content)

    def test_parse_json_object_parses_object(self) -> None:
        raw = '{"summary":"A1学习模型输出","language":"zh"}'
        payload = parse_json_object(raw)
        self.assertEqual(payload, {"summary": "A1学习模型输出", "language": "zh"})

    def test_parse_json_object_invalid_json_raises(self) -> None:
        with self.assertRaises(json.JSONDecodeError):
            parse_json_object('{"summary": "bad",}')

    def test_parse_json_object_non_object_raises_typeerror(self) -> None:
        with self.assertRaises(TypeError):
            parse_json_object("[1,2,3]")

    def test_validate_summary_payload_success(self) -> None:
        payload = {"summary": "A1学习模型输出", "language": "zh"}
        result = validate_summary_payload(payload)
        self.assertIsInstance(result, SummaryResult)
        self.assertEqual(result.summary, "A1学习模型输出")
        self.assertEqual(result.language, "zh")

    def test_validate_summary_payload_missing_summary_raises(self) -> None:
        with self.assertRaises(ValidationError):
            validate_summary_payload({"language": "zh"})

    def test_validate_summary_payload_invalid_language_raises(self) -> None:
        with self.assertRaises(ValidationError):
            validate_summary_payload({"summary": "A1学习模型输出", "language": "en"})

    def test_validate_summary_payload_summary_too_long_raises(self) -> None:
        with self.assertRaises(ValidationError):
            validate_summary_payload({"summary": "a" * 16, "language": "zh"})

    def test_validate_summary_payload_accepts_15_character_summary(self) -> None:
        payload = {"summary": "a" * 15, "language": "zh"}
        result = validate_summary_payload(payload)
        self.assertEqual(result.summary, "a" * 15)
        self.assertEqual(result.language, "zh")

    def test_validate_summary_payload_rejects_16_character_summary(self) -> None:
        with self.assertRaises(ValidationError):
            validate_summary_payload({"summary": "a" * 16, "language": "zh"})

    def test_validate_summary_payload_extra_field_raises(self) -> None:
        with self.assertRaises(ValidationError):
            validate_summary_payload(
                {
                    "summary": "A1学习模型输出",
                    "language": "zh",
                    "extra": "forbidden",
                }
            )

    def test_run_structured_summary_calls_model_once(self) -> None:
        model = FakeChatModel('{"summary":"A1学习模型输出","language":"zh"}')
        run_structured_summary(model, "text")
        self.assertEqual(model.call_count, 1)

    def test_run_structured_summary_returns_validated_result(self) -> None:
        expected = "A1学习模型输出"
        model = FakeChatModel('{"summary":"A1学习模型输出","language":"zh"}')
        result = run_structured_summary(model, "text")
        self.assertIsInstance(result, SummaryResult)
        self.assertEqual(result.summary, expected)
        self.assertEqual(result.language, "zh")

    def test_run_structured_summary_fails_on_invalid_json(self) -> None:
        model = FakeChatModel('{"summary":"bad",}')
        with self.assertRaises(json.JSONDecodeError):
            run_structured_summary(model, "text")

    def test_schema_validation_does_not_prove_factual_correctness(self) -> None:
        payload = {"summary": "月球由奶酪构成", "language": "zh"}
        result = validate_summary_payload(payload)
        self.assertEqual(result.summary, "月球由奶酪构成")
        self.assertEqual(result.language, "zh")


if __name__ == "__main__":
    unittest.main()
