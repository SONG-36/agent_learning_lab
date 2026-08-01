# A1 Lesson 01 Implementation Card

## 1. Lesson 身份

```text
Stage: A1
Lesson: A1 Lesson 01
Title: Single Model Call
Status: CONDITIONAL_PASS
```

## 2. 唯一新增核心概念

在确定性 Python 工作流中加入一次模型调用，观察 Prompt、Message、模型调用和原始输出之间的关系。

## 3. 上游版本锁定

- Repository URL: https://github.com/langchain-ai/langgraph-101
- Commit SHA: 8980930e164769d0becef94b3fb921ddadba2b52
- Retrieved Date: 2026-08-01
- Used Materials: README.md, utils/models.py, notebooks/101/101_langchain_langgraph.ipynb
- 只读使用声明：本节仅作学习定位与实现规划使用，不克隆仓库，不复制上游代码。

## 4. 本地环境审计

- Python 版本：Python 3.12.13（本地环境审计）
- 已安装相关包：langchain-core 1.5.3（通过 `.venv` 安装）
- Provider 变量名存在性：
  - OPENAI_API_KEY = NOT_PRESENT
  - ANTHROPIC_API_KEY = NOT_PRESENT
  - AZURE_OPENAI_API_KEY = NOT_PRESENT
  - GOOGLE_API_KEY = NOT_PRESENT
- 当前是否具备执行真实模型调用：BLOCKED_NO_PROVIDER_KEY

## 5. 输入

- 外部输入：`source_text: str`
- 固定示例：
  - `A0 使用确定性 Python 工作流。`
  - `A1 开始加入一次模型调用。`
- 非法输入：
  - 非字符串
  - 空字符串
  - 纯空格字符串

## 6. 预期数据流

外部调用 `run_single_model_call(source_text)`  
→ `validate_text`  
→ `build_messages`  
→ `model.invoke(messages)`  
→ 获取原始 `AIMessage`  
→ 返回原始输出

## 7. 各对象职责

- Prompt  
  给模型的任务说明和输入内容，定义模型要做的文本生成任务。
- Message  
  带有角色（如 `system` / `user`）与内容的聊天输入结构。
- Model  
  根据 Message 生成候选输出。
- Raw output  
  模型未经业务 Schema 与事实校验的返回文本。
- Deterministic code  
  负责输入校验、Message 构造、模型调用触发、异常传播和返回读取。

## 8. 模型与代码边界

模型负责生成候选文本。  

确定性代码负责：
- 校验输入；
- 构造 Message；
- 发起调用；
- 接收返回；
- 处理调用失败。  

本课不验证模型内容是否真实。  
本课不保证同一输入每次措辞相同。

## 9. 本课不做

- 不使用 Tool Calling
- 不使用 Agent Loop
- 不使用 LangGraph Graph
- 不使用 Schema
- 不使用 Pydantic
- 不使用 Structured Output
- 不使用 RAG
- 不使用多模型
- 不搭 Provider 配置框架
- 不复制 `langgraph-101` 的 `utils/models.py`
- 不进入 A1 Lesson 02

## 10. 计划函数

```python
validate_text(source_text)
build_messages(source_text)
call_model_once(model, messages)
run_single_model_call(model, source_text)
```

- `validate_text`: 仅做类型与空值校验，返回清洗后的文本。
- `build_messages`: 将清洗后文本包装为模型可接受的消息序列。
- `call_model_once`: 发起一次且仅一次模型调用，读取并返回模型响应。
- `run_single_model_call`: 按流程串联其余函数，返回原始模型文本。

实际实现函数：

- `validate_text`
- `build_messages`
- `call_model_once`
- `run_single_model_call`

## 11. 计划测试

离线测试必须使用 Fake 或 Mock Model，不调用真实 API。

1. 合法文本通过校验；
2. 首尾空格被清理；
3. 空文本抛出 `ValueError`；
4. 非字符串抛出 `TypeError`；
5. `build_messages` 生成正确角色和内容；
6. 模型只被调用一次；
7. 传给模型的 Message 与预期一致；
8. 原始模型文本被正确返回；
9. 模型异常不会被伪装成成功；
10. 离线测试不访问网络。

真实模型调用仅保留为独立 Smoke Test，不纳入稳定单测。

## 环境记录

- 使用解释器版本：Python 3.12.13
- `.venv` 创建状态：已创建，`./.venv` 存在
- langchain-core 精确版本：1.5.3
- Provider Key 状态：OPENAI/ANTHROPIC/AZURE_OPENAI/GOOGLE 全部 NOT_PRESENT
- 真实模型调用状态：BLOCKED_NO_PROVIDER_KEY

## 真实调用状态

离线实现可以验证调用边界和 Message 流程。

由于没有 Provider Key，本次尚未证明真实远程模型调用成功。  
A1 Lesson 01 Gate 在真实 Smoke Test 完成前最多只能是 CONDITIONAL_PASS。

## 12. 运行前预测区

我认为 Prompt 是：

我认为 Message 和普通字符串的区别是：

我预测模型收到的消息顺序是：

我预测模型调用次数是：

我预测 Fake Model 返回什么，程序就会：

我预测真实模型对同一输入是否一定逐字相同：

我认为原始输出为什么不能直接视为事实：

## 13. 本人手工修改题

模型初始 System Message 要求“用一句中文概括”。  
由 Andy 本人将它修改为：
“用不超过 20 个汉字的一句话概括。”

Andy 必须同时修改或新增对应测试。

## 14. 离线运行结果

- Python：3.12.13
- langchain-core：1.5.3
- Message 数量：2
- Message 顺序：SystemMessage → HumanMessage
- model.invoke 调用次数：1
- Fake Model 返回：`A1 引入了单次模型调用。`
- 工作流最终返回：与 `AIMessage.content` 完全一致
- 离线单元测试：11/11
- A0 回归测试：13/13

## 15. 核心理解

- Prompt 是交给模型的任务要求和上下文内容。
- Message 是带有角色与内容的聊天输入对象。
- 本课先构造 `SystemMessage`，再构造 `HumanMessage`。
- `model.invoke(messages)` 发起一次模型调用。
- 模型返回 `AIMessage`。
- 程序读取并原样返回 `AIMessage.content`。
- 模型生成的是候选文本，不是已经验证的事实。

## 16. 手工修改记录

- Andy 本人修改：生产代码中的 System Message 增加“不超过 20 个汉字”的约束。
- 对应测试断言：由 Codex 补充。
- Andy 本人测试修改：NOT_COMPLETED。

## 17. 真实模型 Smoke Test 状态

Status: BLOCKED_NO_PROVIDER_KEY

当前未配置 OpenAI、Anthropic、Azure OpenAI 或 Google Provider Key。  
本课未调用真实远程模型，未证明真实 Provider 集成成功。  
该阻塞不影响以下离线学习结果：

- Message 构造；
- 单次 invoke 调用；
- 调用次数验证；
- 原始输出读取；
- 异常传播；
- Fake Model 离线测试。

真实模型调用不得加入稳定单元测试。

## 18. A1 Lesson 01 Gate

- Prompt 理解：PASS
- Message 理解：PASS
- Model / invoke 理解：PASS
- Raw output 理解：PASS
- 运行前预测：PASS
- 离线测试：PASS
- Fake Model Smoke Test：PASS
- Andy 本人生产代码修改：PASS
- Andy 本人测试修改：NOT_COMPLETED
- 真实模型 Smoke Test：BLOCKED_NO_PROVIDER_KEY
- 最终结果：CONDITIONAL_PASS
