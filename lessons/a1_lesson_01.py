"""A1 Lesson 01: minimal single-model-call workflow."""

from __future__ import annotations

from typing import Protocol, Sequence

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage


class InvokableChatModel(Protocol):
    def invoke(self, messages: Sequence[BaseMessage]) -> AIMessage:
        ...


def validate_text(source_text: object) -> str:
    if not isinstance(source_text, str):
        raise TypeError("source_text must be a string")
    normalized = source_text.strip()
    if not normalized:
        raise ValueError("source_text cannot be empty")
    return normalized


def build_messages(source_text: str) -> list[BaseMessage]:
    prompt = "不超过 20 个汉字"
    content = f"请概括以下内容：\n\n{source_text}"
    return [
        SystemMessage(content=prompt),
        HumanMessage(content=content),
    ]


def call_model_once(
    model: InvokableChatModel,
    messages: Sequence[BaseMessage],
) -> str:
    response = model.invoke(messages)
    if not isinstance(response, AIMessage):
        raise TypeError("model.invoke must return AIMessage")
    content = response.content
    if not isinstance(content, str):
        raise TypeError("AIMessage.content must be a string")
    return content


def run_single_model_call(model: InvokableChatModel, source_text: object) -> str:
    validated = validate_text(source_text)
    messages = build_messages(validated)
    return call_model_once(model, messages)
