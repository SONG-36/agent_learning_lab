from __future__ import annotations

import unittest

from langchain_core.messages import AIMessage

from lessons.a1_lesson_01 import (
    BaseMessage,
    HumanMessage,
    SystemMessage,
    build_messages,
    call_model_once,
    run_single_model_call,
    validate_text,
)


class FakeChatModel:
    def __init__(self, output: str = "", raise_error: Exception | None = None):
        self.output = output
        self.raise_error = raise_error
        self.call_count = 0
        self.last_messages: list[BaseMessage] = []

    def invoke(self, messages: list[BaseMessage]) -> AIMessage:
        self.call_count += 1
        self.last_messages = list(messages)
        if self.raise_error is not None:
            raise self.raise_error
        return AIMessage(content=self.output)


class TestA1Lesson01(unittest.TestCase):
    def test_validate_text_returns_clean_string(self) -> None:
        self.assertEqual(validate_text("  hi world  "), "hi world")

    def test_validate_text_rejects_empty(self) -> None:
        with self.assertRaises(ValueError):
            validate_text("")

    def test_validate_text_rejects_non_string(self) -> None:
        with self.assertRaises(TypeError):
            validate_text(123)

    def test_build_messages_shape(self) -> None:
        messages = build_messages("abc")
        self.assertEqual(len(messages), 2)
        self.assertIsInstance(messages[0], SystemMessage)
        self.assertIsInstance(messages[1], HumanMessage)
        self.assertIn("不超过 20 个汉字", messages[0].content)

    def test_build_messages_content(self) -> None:
        messages = build_messages("abc")
        self.assertEqual(
            messages[1].content,
            "请概括以下内容：\n\nabc",
        )

    def test_call_model_once_returns_raw_text(self) -> None:
        model = FakeChatModel("模型回复")
        text = call_model_once(model, [SystemMessage(content="s"), HumanMessage(content="h")])
        self.assertEqual(text, "模型回复")

    def test_fake_model_called_once(self) -> None:
        model = FakeChatModel("ok")
        run_single_model_call(model, "  abc ")
        self.assertEqual(model.call_count, 1)

    def test_call_model_once_propagates_exception(self) -> None:
        class CustomError(RuntimeError):
            pass

        model = FakeChatModel(raise_error=CustomError("boom"))
        with self.assertRaises(CustomError):
            run_single_model_call(model, "abc")

    def test_run_single_model_call_returns_raw_output(self) -> None:
        expected = "raw text"
        model = FakeChatModel(expected)
        result = run_single_model_call(model, "  abc ")
        self.assertEqual(result, expected)

    def test_run_single_model_call_flow_messages_order(self) -> None:
        model = FakeChatModel("ok")
        run_single_model_call(model, "abc")
        self.assertEqual(len(model.last_messages), 2)
        self.assertIsInstance(model.last_messages[0], SystemMessage)
        self.assertIsInstance(model.last_messages[1], HumanMessage)

    def test_call_model_once_requires_ai_message_and_string_content(self) -> None:
        class BadModel:
            def invoke(self, messages: list[BaseMessage]) -> object:  # type: ignore[override]
                return {"content": "not ai message"}

        with self.assertRaises(TypeError):
            call_model_once(BadModel(), [SystemMessage(content="s"), HumanMessage(content="h")])

if __name__ == "__main__":
    unittest.main()
