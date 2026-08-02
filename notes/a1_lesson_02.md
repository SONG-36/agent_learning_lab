# A1 Lesson 02 Notes

## 1. Lesson 身份

```text
Stage: A1
Lesson: A1 Lesson 02
Title: Structured Output and Deterministic Validation
Status: PASS
```

## 2. 唯一新增核心概念

把模型原始文本转换为经过确定性 Schema 校验的结构化对象。

## 3. 核心数据流

`source_text → validate_text → build_structured_messages → model.invoke → raw_output → json.loads → dict → Pydantic validation → SummaryResult or error`

## 4. 三个数据层级

### Raw JSON string

模型返回的字符串，例如：

```text
'{"summary":"A1学习模型输出","language":"zh"}'
```

### Parsed dict

`json.loads` 后的 Python 字典。

### Validated object

通过 `SummaryResult` 校验后的结构化对象。

## 5. 四类结果

### 合法

JSON 语法正确，字段和类型符合 Schema。

### JSON 语法错误

抛出：

```text
json.JSONDecodeError
```

### JSON 语法正确但结构错误

- 缺字段；
- 字段值不允许；
- summary 太长；
- 出现额外字段。

抛出：

```text
pydantic.ValidationError
```

### 结构正确但事实错误

可能通过 Schema。

明确声明：格式正确不等于事实正确。

## 6. 模型与确定性代码边界

模型负责：

- 生成候选 JSON 文本。

确定性代码负责：

- 输入校验
- Message 构造
- 调用模型
- JSON 解析
- Schema 校验
- 拒绝非法结果

## 7. 本课不做

- 不使用真实模型；
- 不使用 `with_structured_output`；
- 不使用 Tool；
- 不使用 Loop；
- 不使用 Graph；
- 不自动修复 JSON；
- 不验证事实；
- 不进入 A2；

## 8. 运行前预测区

## 9. 本人手工修改题

初始 Schema：

```python
summary: str = Field(min_length=1, max_length=20)
```

由 Andy 本人改为：

```python
summary: str = Field(min_length=1, max_length=15)
```

Andy 必须亲手修改：

1. Schema；
2. 至少一条相关测试。

Codex 不得代做。

## 10. Gate

Lesson 02 通过要求：

- 能区分 `raw string`、`dict`、`validated object`；
- 能区分 `JSONDecodeError` 与 `ValidationError`；
- 能解释 Schema 能证明什么、不能证明什么；
- 运行前预测完成；
- 离线测试通过；
- Andy 本人完成 max_length 修改；
- Andy 本人修改对应测试；
- A0 和 A1 Lesson 01 回归测试通过；
- Lesson 笔记、`notes/README.md`、进度和 Commit 同步更新。

## 环境与依赖记录

- Python 版本：3.12.13
- langchain-core：1.5.3
- Pydantic：2.13.4
- Pydantic 已成为本课直接依赖
- 未安装 Provider SDK
- 未调用真实模型

## 11. 实际执行结果

- Python：3.12.13
- langchain-core：1.5.3
- Pydantic：2.13.4
- Lesson 02 单测：19 / 19 PASS
- A1 Lesson 01 回归：11 / 11 PASS
- A0 回归：13 / 13 PASS
- 全部测试：43 / 43 PASS
- 离线 Smoke Test：
  - 合法结构：PASS
  - 非法 JSON：PASS
  - Schema 不合法：PASS
  - 结构正确但事实错误：PASS

## 12. 核心理解

- 模型返回的 `AIMessage.content` 首先是字符串。
- `json.loads` 负责将 raw JSON string 转成 Python object。
- `parse_json_object` 负责确认解析结果是 dict。
- `Pydantic Schema` 负责 dict → validated `SummaryResult`。
- `JSONDecodeError` 表示 JSON 语法无法解析。
- `ValidationError` 表示 JSON 语法可解析，但不符合 Schema。
- Schema 只能保证结构、字段、长度和枚举约束；不能证明内容事实正确。

## 13. Andy 本人修改

- Andy 本人修改：
  - `SummaryResult.summary` 的 `max_length` 从 `20` 修改为 `15`。
- Andy 本人测试修改：
  - `test_validate_summary_payload_accepts_15_character_summary`
  - `test_validate_summary_payload_rejects_16_character_summary`

## 14. 模型与代码职责

- 模型负责生成候选 JSON 字符串。
- 确定性代码负责：
  - 输入校验
  - Message 构造
  - 模型调用边界
  - JSON 解析
  - 字典类型检查
  - Schema 校验
  - 拒绝非法结果
- 本课没有实现事实核验。

## 15. Gate

- 运行前预测：PASS
- raw string / dict / validated object：PASS
- JSONDecodeError / ValidationError：PASS
- Schema 与事实边界：PASS
- 离线测试：PASS
- Andy 本人 Schema 修改：PASS
- Andy 本人测试修改：PASS
- 回归测试：PASS
- 真实 Provider：NOT_VERIFIED
- 理解评分：15/18（83.3%）
- Lesson Gate：PASS

## 对应 Commit

``7390776 learn: complete A1 lesson 02 structured output``

## 16. 注意

真实 Provider 未验证不作为 Lesson 02 阻塞项。

我认为 JSON 字符串和 Python 字典的区别是：

JSON 字符串本质上是一段文本，即使外观看起来像字典，也不能直接按键读取。
经过 json.loads 解析后，才会变成 Python 字典。

我预测合法 JSON 会依次经过：

模型返回原始 JSON 字符串
→ json.loads 解析为 Python 字典
→ Pydantic 按 SummaryResult Schema 校验
→ 成功生成 SummaryResult 对象。

我预测非法 JSON 会在哪一步失败：

会在 json.loads 解析阶段失败，并抛出 JSONDecodeError，
因为它连合法 JSON 语法都不满足。

我预测缺少 summary 会在哪一步失败：

JSON 可能可以正常解析为字典，
但会在 Pydantic Schema 校验阶段失败，并抛出 ValidationError，
因为 summary 是必填字段。

我预测 language="en" 会发生什么：

JSON 解析可以成功，
但 Pydantic 校验会失败，因为 language 只允许固定值 "zh"。

我预测 summary 超过 15 个字符会发生什么：

JSON 解析可以成功，
但会在 Pydantic 校验阶段抛出 ValidationError，
因为当前 Schema 的 max_length 已修改为 15。

我预测额外字段会发生什么：

JSON 解析可以成功，
但 Pydantic 会因为 extra="forbid" 拒绝未定义字段，
并抛出 ValidationError。

我认为结构正确但事实错误为什么仍可能通过：

因为 Schema 只检查字段、类型、长度、固定值和额外字段，
不会检查 summary 表达的事实是否真实。
因此“月球由奶酪构成”虽然内容错误，
只要结构符合规则，仍可能通过 Schema。
