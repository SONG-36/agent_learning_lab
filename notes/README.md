# Line A Learning Notes Index

本文件是累计学习索引，不替代：

- `LINE_A_LEARNING_CHARTER.md`
- `LINE_A_PROGRESS.md`
- 各 Lesson 的独立笔记
- 源码与测试

完整细节以对应 Lesson 笔记、代码、测试和 Git 历史为准。

## A0 Lesson 01：确定性 Python 工作流

### Status

PASS

### 核心数据流

`run_workflow(topic) → validate_topic → fake_search → filter_results → format_output`

### 已掌握概念

- `dict`、`list` 和嵌套结构
- `topic` 作为本地查询键
- 输入校验（空值、空白、类型）
- 查询与过滤职责分离
- `score` 作为内部过滤字段
- 内部结构与外部输出契约的区别
- 确定性输入与可重复输出
- 离线单元测试
- 生产代码与测试代码的职责分离

### 关键验证

- 测试：13 用例，记录为 PASS
- 本人修改内容：`format_output` 增加 `source_type = "local_fixture"`
- 关键组件影响：删除 `filter_results` 会导致低分结果未过滤并影响 `result_count`

### 文件索引

- 笔记：`notes/a0_lesson_01.md`
- 源码：`lessons/a0_lesson_01.py`
- 测试：`tests/test_a0_lesson_01.py`

### 对应 Commit

- `978d2c8` — `learn: complete A0 deterministic workflow`

## A1 Lesson 01：单次模型调用

### Status

`CONDITIONAL_PASS`

### 核心数据流

`run_single_model_call(model, source_text) → validate_text → build_messages → call_model_once → model.invoke(messages) → AIMessage.content → raw output`

### 已掌握概念

- Prompt 是任务要求与上下文
- Message 是带角色和内容的输入对象
- `SystemMessage`
- `HumanMessage`
- `AIMessage`
- `model.invoke()`
- Fake Model 与真实 Provider 的区别
- 模型调用次数为 1
- 原始模型输出与业务事实验证边界
- 模型生成与确定性代码控制的分工

### 工程环境

- Python 版本：3.12.13
- `langchain-core`：1.5.3
- `.venv`：存在，但不纳入 Git 管理
- Provider SDK：未安装 `langchain-openai`、`langchain-anthropic`
- Provider Key：未配置（`OPENAI_API_KEY / ANTHROPIC_API_KEY / AZURE_OPENAI_API_KEY / GOOGLE_API_KEY` 均未设置）

### 关键验证

- A1 离线测试：11 用例，记录为 PASS
- A0 回归测试：13 用例，记录为 PASS
- Fake Model Smoke Test：PASS
- Message 顺序：`SystemMessage` → `HumanMessage`
- `model.invoke` 调用次数：1
- Andy 本人修改：PASS
- Codex 补充的测试修改：PASS（`test_build_messages_shape` 中约束性断言）
- 真实模型 Smoke Test：`BLOCKED_NO_PROVIDER_KEY`

### 文件索引

- 笔记：`notes/a1_lesson_01.md`
- 源码：`lessons/a1_lesson_01.py`
- 测试：`tests/test_a1_lesson_01.py`

### 上游来源

- Repository: `https://github.com/langchain-ai/langgraph-101`
- Commit: `8980930e164769d0becef94b3fb921ddadba2b52`

### 对应 Commit

- `71123e9` — `learn: complete A1 single model call`

### 当前限制

- 真实模型 Smoke Test：`BLOCKED_NO_PROVIDER_KEY`
- 离线调用边界与 Fake Model 验证已完成
- 真实模型调用未进入稳定单元测试

## A1 Lesson 02：结构化输出与确定性校验

### Status

``7390776 learn: complete A1 lesson 02 structured output``

### 核心数据流

`source_text → Message → AIMessage.content / raw string → json.loads → dict → Pydantic validation → SummaryResult`

### 已掌握概念

- JSON 文本与 Python 字典
- `json.loads`
- Schema
- Pydantic
- `BaseModel`
- `Field`
- `Literal`
- `extra="forbid"`
- `JSONDecodeError`
- `ValidationError`
- 结构正确不等于事实正确
- `SummaryResult` 是给后续确定性代码消费的数据对象

### 文件索引

- 笔记：`notes/a1_lesson_02.md`
- 源码：`lessons/a1_lesson_02.py`
- 测试：`tests/test_a1_lesson_02.py`

### 当前限制

- 真实 Provider 集成：NOT_VERIFIED
- 事实核验：NOT_IMPLEMENTED

## Lesson Index

| Stage | Lesson | Core Concept | Status | Notes | Code | Tests | Commit |
|---|---|---|---|---|---|---|---|
| A0 | Lesson 01 | Deterministic Python Workflow | PASS | [Notes](a0_lesson_01.md) | [Code](../lessons/a0_lesson_01.py) | [Tests](../tests/test_a0_lesson_01.py) | 978d2c8 |
| A1 | Lesson 01 | Single Model Call | CONDITIONAL_PASS | [Notes](a1_lesson_01.md) | [Code](../lessons/a1_lesson_01.py) | [Tests](../tests/test_a1_lesson_01.py) | 71123e9 |
| A1 | Lesson 02 | Structured Output and Deterministic Validation | PASS | [Notes](a1_lesson_02.md) | [Code](../lessons/a1_lesson_02.py) | [Tests](../tests/test_a1_lesson_02.py) | `7390776 learn: complete A1 lesson 02 structured output` |
