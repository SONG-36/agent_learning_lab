"""A1 Lesson 02: structured output with deterministic validation."""

from __future__ import annotations

import json
from typing import Literal

from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from pydantic import BaseModel, ConfigDict, Field

from lessons.a1_lesson_01 import InvokableChatModel, call_model_once, validate_text


class SummaryResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    summary: str = Field(min_length=1, max_length=15)
    language: Literal["zh"]


def build_structured_messages(source_text: str) -> list[BaseMessage]:
    normalized = source_text.strip()
    system_content = (
        "你是一个文本概括助手。\n"
        "只返回一个 JSON 对象，不要返回 Markdown 或解释文字。\n"
        "对象只能包含：\n"
        "- summary：不超过 15 个字符的中文概括\n"
        '- language：固定为 "zh"'
    )
    human_content = f"请概括以下内容：\n\n{normalized}"

    return [
        SystemMessage(content=system_content),
        HumanMessage(content=human_content),
    ]


def parse_json_object(raw_output: str) -> dict[str, object]:
    payload = json.loads(raw_output)
    if not isinstance(payload, dict):
        raise TypeError("model output must be a JSON object")
    return payload


def validate_summary_payload(payload: dict[str, object]) -> SummaryResult:
    return SummaryResult.model_validate(payload)


def run_structured_summary(
    model: InvokableChatModel,
    source_text: object,
) -> SummaryResult:
    validated_text = validate_text(source_text)
    messages = build_structured_messages(validated_text)
    raw_output = call_model_once(model, messages)
    payload = parse_json_object(raw_output)
    return validate_summary_payload(payload)


__all__ = [
    "SummaryResult",
    "build_structured_messages",
    "parse_json_object",
    "run_structured_summary",
    "validate_summary_payload",
]
