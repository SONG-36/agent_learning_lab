# Line A Agent Learning Charter

## 1. 文档身份

| 项目 | 内容 |
|---|---|
| 文档名称 | Line A Agent Learning Charter |
| 版本 | v1.0 |
| 负责人 | Andy |
| 外部学习评审 | ChatGPT |
| 代码执行工具 | Codex |
| 当前状态 | Active |
| 当前开放阶段 | A0 |
| 最后更新时间 | 2026-08-01 |

本文档是线 A 的唯一全局课程事实源。新增阶段、核心概念、框架、依赖、外部工具或业务场景，以及修改毕业目标或课程通过条件，必须先修改本文档

## 2. 问题定义

此前的失败循环是：

```text
不懂 Agent → 让 Codex 生成完整框架 → 代码规模扩大 → 抽象层增加
→ 本人无法解释 → 无法审核正确性 → 继续依赖 Codex
```

线 A 用以下顺序打断它：

```text
先理解最小机制 → 能解释 → 能预测 → 能亲手修改 → 能用测试证明
→ 再阅读框架实现 → 最后才向业务迁移
```

Codex 能生成代码，不等于项目负责人完成了学习。可视化工具用于观察真实执行，不代替代码理解，也不作为正确性的事实源。

## 3. 毕业目标与核心问题

完成 Line A Core 后，Andy 能独立画出单 Agent 完整数据流，说明输入来源与 State 演变，区分模型、确定性代码、外部工具和人工决策；解释 Tool Calling、Loop、路由与终止；预测失败和编造位置；用离线测试与 Trace 证明行为；阅读、拆解中等规模 LangGraph 项目并完成小范围修改；为业务团队写出可执行的 Agent 产品规格。

所有课程最终回答六个问题：

1. 数据从哪里进来？
2. 中间经过哪些转换？
3. 哪一步由模型完成？
4. 哪一步必须由确定性代码完成？
5. 系统可能在哪里说谎？
6. 如何证明它做对了？

非毕业目标：独立开发生产级后端、掌握全部 LangChain API、开发通用 Agent 框架，或成为前端／平台工程师。

## 4. 范围与工具分工

Line A Core 不做 TikTok 真实业务、完整 RAG、数据库或向量数据库、生产 API、UI、自研可视化前端、拖拽节点平台、多 Agent、权限、部署、完整监控平台、通用框架、Provider／Prompt／Tool Registry、企业目录模板或未来需求预埋。RAG、Memory、多 Agent 只能在 Core 毕业后作为可选扩展，不能混入 A0–A7。

| 工具 | 角色 | 最早允许阶段 | 禁止用途 |
|---|---|---:|---|
| Python | 理解确定性程序和手写 Loop | A0 | 搭通用框架 |
| `langchain-ai/langgraph-101` | 外部只读课程素材（PLANNED / TO_BE_VERIFIED） | A1 | 整体复制改造成业务系统 |
| LangSmith Studio | 观察 Graph、节点、状态和调用（PLANNED / TO_BE_VERIFIED） | A2 | 把看懂图当作理解代码 |
| Phoenix | Trace、数据集、评估实验（PLANNED / TO_BE_VERIFIED） | A4 | A0 提前安装复杂平台 |
| LangGraph | 映射手写 Loop 到图 | A5 | A3 前直接依赖框架 |
| Langflow/Flowise | 积木式概念对照（PLANNED / TO_BE_VERIFIED） | A5 后 | 作为理解证明或生产基座 |
| `data-enrichment` | 综合拆解案例（PLANNED / TO_BE_VERIFIED） | A6 | 直接复制成本地框架 |
| Codex | 最小实现、测试、审计和取证 | 全程受控 | 代替学习、扩张架构、宣布通过 |

首次正式使用任何外部教材或开源项目时，必须记录以下版本信息：

```text
Repository URL
Commit SHA 或 Release
Retrieved Date
Used Files / Notebooks
Local Read-only Path
```

未记录版本前，不得开始基于该上游内容的课程实现。不得为此规则现在克隆任何上游仓库。

## 5. 阶段路线 A0–A7

每阶段只引入一个核心概念；前一阶段通过 Gate 并由 Andy 确认后，下一阶段才可解锁。未通过时均停止扩张，缩小为最小实验，补齐解释、预测、本人修改和本人测试后重评。

### A0：确定性 Python 工作流

- **目标／唯一新增概念：** 明白 Agent 外围先是普通软件；`输入 → 校验 → 转换 → 输出 → 测试`。
- **前置／允许：** 无；仅普通 Python 和离线测试。
- **禁止：** LLM、LangChain、LangGraph、Tool Calling、网络、外部 API、Pydantic、UI。
- **最小产出：** 一个小型确定性工作流、离线测试、数据流图、一次 Andy 手工修改及学习记录。
- **必须回答：** 每次转换的输入输出、校验失败路径、测试如何证明结果。
- **通过闸门：** 不看代码讲清完整流；运行前预测输出和失败；本人改动并修改／新增一个测试；六问评分达标。
- **未通过：** 删除多余抽象，只保留单条数据流，再做预测和测试。

### A1：单次模型调用与结构化输出

- **目标／唯一新增概念：** 模型输入输出。
- **前置／允许：** A0 Gate；最基础的 `langgraph-101` 只读素材（PLANNED / TO_BE_VERIFIED），最小单次模型实验。
- **禁止：** Tool Calling、Agent Loop、LangGraph Graph、RAG、多工具。
- **最小产出：** Prompt／Message 到原始输出再到结构化校验的最小示例、失败用例和解释记录。
- **必须回答：** Prompt、Message、原始输出、Schema 各是什么；为何模型输出不等于事实；校验失败如何呈现。
- **通过闸门：** 能预测合法与不合法输出，指出模型与事实的边界，并完成本人修改和测试。
- **未通过：** 回到单次调用；不加工具或循环，用固定样例补足校验证明。

### A2：Tool Calling 与可视化观察

- **目标／唯一新增概念：** 模型提出工具调用，确定性代码执行工具。
- **前置／允许：** A1 Gate；一个受控工具；LangSmith Studio 观察真实调用（PLANNED / TO_BE_VERIFIED）。
- **禁止：** 多工具编排、Agent Loop、把 Studio 图当作正确性证据。
- **最小产出：** Tool Schema、参数、Tool Call、Tool Result、失败路径，以及真实执行观察记录。
- **必须回答：** 模型怎样表达意图和参数？程序何时执行函数？工具失败后谁处理？
- **通过闸门：** 能口述“模型不会直接执行 Python 函数；程序才执行”，并预测参数或工具失败。
- **未通过：** 退回一个工具和一次调用；用日志／测试核对，不扩展可视化。

### A3：手写最小 Agent Loop

- **目标／唯一新增概念：** 循环决策。
- **前置／允许：** A2 Gate；普通 Python、受控模型／工具、离线测试。
- **禁止：** LangGraph，及任何图框架。
- **最小产出：** 手写 `while → model decision → tool execution → observation → state update → finish or continue`，含 State、step、action、observation、maximum steps、finish、break 和失败退出。
- **必须回答：** 每轮 State 如何变？何时继续、终止或失败？最大步数为何必要？
- **通过闸门：** 完整画出 Loop，预测至少两条失败路径并以测试证明；A3 未通过，绝对禁止进入 LangGraph。
- **未通过：** 固定为单一 Loop 和有限状态；移除框架化封装，再验证终止。

### A4：失败、可靠性、测试、Trace 与评估

- **目标／唯一新增概念：** 证明系统不是碰巧成功。
- **前置／允许：** A3 Gate；Fake Model、Fake Tool、离线测试；确有学习必要才引入 Phoenix（PLANNED / TO_BE_VERIFIED）。
- **禁止：** 为 Phoenix 搭平台、依赖真实模型或网络作为唯一测试。
- **最小产出：** 固定测试集；非法参数、工具失败、空结果、结构化错误、最大循环的测试；Trace／数据集／评估记录（如引入）。
- **必须回答：** 证据和来源在哪？Trace 证明什么、不证明什么？自我反思为何不等于事实验证？
- **通过闸门：** 离线复现失败，解释评估标准，分清工具结果、模型判断与事实验证，并完成本人测试改动。
- **未通过：** 使用 Fake 依赖重建可重复测试；删去观测平台和偶然成功案例。

### A5：迁移到 LangGraph

- **目标／唯一新增概念：** 将已理解的手写 Loop 转换为 Graph。
- **前置／允许：** A4 Gate；LangGraph。A5 Gate 通过后，Langflow 或 Flowise（PLANNED / TO_BE_VERIFIED）可作为可选观察实验，只能二选一、默认不安装；如引入新的学习负担，可以完全跳过。
- **禁止：** 将拖拽平台作为必修内容、理解证明或业务基座；以画布自动生成大型代码；自研节点编辑器。
- **最小产出：** 仅将同一普通 Python Agent Loop 映射到 LangGraph：普通变量→State，函数→Node，if/else→Conditional Edge，循环→Graph 回边，列表追加→Reducer，break→End。
- **必须回答：** Graph 中每个元素对应哪段手写逻辑？框架带来什么价值，未改变什么行为？
- **通过闸门：** 从 Python 与 Graph 两方向都能还原数据流、路由和终止。Langflow／Flowise 不属于 A5 必须产出，也不参与 A5 Gate；拖拽成功不等于理解成功。
- **未通过：** 回到 A3 Loop 对照，删除新增图节点或可视化复杂度。

### A6：拆解 `data-enrichment`

- **目标／唯一新增概念：** 综合阅读与审计真实项目。
- **前置／允许：** A5 Gate；`data-enrichment` 仅作只读案例（PLANNED / TO_BE_VERIFIED）。
- **禁止：** 复制其项目结构或本地化为框架。
- **最小产出：** 拆解 InputState、State、OutputState、Model Node、Search／Scrape／Info Tool、Reflection、Conditional Route、Loop、Max Loops、Structured Output、测试、风险与可能说谎位置。
- **必须回答：** 哪些是通用模式、哪些是业务实现、哪些不适合生产、哪里不构成事实验证？
- **通过闸门：** 先在不运行代码的情况下独立预测执行图；再通过受控运行或 Studio Trace 验证；记录预测与实际的差异；并指出失败与证据缺口、提出一个小范围审计修改建议。
- **未通过：** 只读回到单一子流审计；停止复制和新增文件。

### A7：毕业项目与线 B 迁移设计

- **目标／唯一新增概念：** 独立整合。
- **前置／允许：** A6 Gate；已通过的单 Agent 模式及既有工具。
- **禁止：** TikTok 真实业务、业务工作台或生产框架。
- **最小产出：** 中立小型单 Agent：`受控输入 → 一个或两个工具 → Agent Loop → 结构化输出 → 证据 → 校验 → 明确终止`；完整数据流、State 生命周期、边界、失败路径、离线测试、Trace、口述、手工修改、架构删除题和线 B 单模式迁移设计。
- **必须回答：** 删除任一组件有何影响？模型、代码、工具、人工各负责什么？迁移到线 B 的最小已通过模式是什么？
- **通过闸门：** 完成第 10 节全部条件，并经 ChatGPT 理解审核、Andy 确认；毕业 Gate 必须可使用 Fake Model 和 Fake Tool 离线、可重复地通过，真实模型运行只能作为补充演示；不得由 Codex 宣布通过。
- **未通过：** 拆回已通过模式，去掉业务化内容，补齐证据后再整合。

## 6. 每课合同、证据与 Gate

每课开始前必须填写：

```text
1. 本课唯一新增核心概念是什么？
2. 输入是什么？ 3. 输出是什么？ 4. State 有哪些字段？
5. 模型做什么？ 6. 确定性代码做什么？ 7. 外部工具做什么？ 8. 人工做什么？
9. 可能失败在哪里？ 10. 如何证明正确？ 11. 最多允许修改哪些文件？ 12. 本课明确不做什么？
```

流程固定为：课前实现卡 → Codex 最小实现 → Andy 运行前预测 → 运行并比较 → Andy 手工修改 → Andy 新增或修改测试 → 删除组件影响分析 → 外部理解评审 → Gate。

每课缺一不可的证据是：不看代码的**解释**；运行前对节点顺序、State、输出、路由和失败的**预测**；至少一项 Andy 本人的**修改**；至少一项 Andy 本人新增或修改的**证明**测试。Codex 不得代答预测题、代做手工修改或本人负责的测试。

## Lesson Closure Record Protocol

每个 Lesson 在宣布通过前，必须先完成且同步以下四类记录：

1. 对应 Lesson 笔记（如 `notes/a0_lesson_01.md` / `notes/a1_lesson_01.md`）
2. `notes/README.md` 累计知识索引
3. `LINE_A_PROGRESS.md` 课程进度
4. 对应 Git Commit

任一缺失都视为：

```text
Lesson Closure: INCOMPLETE
```

不得推进下一 Lesson 代码实现。

每课独立笔记必须至少包含：

- Lesson 目标
- 唯一新增核心概念
- 数据流
- 新增术语
- 模型职责
- 确定性代码职责
- 输入与输出
- 运行前预测
- 实际运行结果
- 测试结果
- Andy 本人修改
- 测试修改是谁完成
- 当前限制
- Gate 结果
- 上游来源与版本（如使用）

不适用项必须使用：

```text
NOT_APPLICABLE
```

`notes/README.md` 在每课结束时必须同步更新：
- Lesson Index
- 已掌握概念
- 核心数据流
- 文件位置
- 测试结果
- 限制与阻塞
- Gate
- Commit

`LINE_A_PROGRESS.md` 在每课结束时必须同步更新：
- Current Stage
- Current Lesson
- Tests
- Prediction
- Manual Change
- Understanding Score
- Gate
- Current Blocker
- Next Allowed Action

未提前更新上述内容，需触发：

```text
LESSON_CLOSURE_PROTOCOL_INCOMPLETE
```

并停止提交。

对于 `CONDITIONAL_PASS`，Commit message 可仍使用 `learn: complete ...`，但笔记与进度必须明确保留阻塞项与待办。

只有在同时满足：

```text
Lesson Notes: UPDATED
Learning Index: UPDATED
Progress: UPDATED
Tests: PASSED or explicitly BLOCKED
Git Commit: CREATED
Worktree: CLEAN
```

后，才能将下一课设置为：

```text
Next Lesson Planning: OPEN
```

评分为 0（完全不知道）、1（只能复述术语）、2（能解释局部机制）、3（能解释完整过程、预测失败并设计验证）。Gate 条件：总分至少 80%；六个核心问题以及输入、State、模型、工具、路由、终止、测试均不低于 2；且本人完成预测、手工修改、测试修改和删除组件影响解释。流程仅能是：Codex 提供实现和测试证据 → Andy 完成预测、解释和手工修改 → ChatGPT 审核理解 → Andy 确认是否进入下一阶段。Codex 不得宣布通过。

## 7. Visualization-First Learning Protocol

采用“先观察 → 再单步理解 → 最后拼装”。每阶段按需呈现流程图、当前节点、State Before／After／Diff、模型输入输出、工具参数与结果、路由原因和 Timeline。现有工具只显示真实执行；代码和测试才是行为事实源。UI 显示成功不等于实现正确，拖拽成功不等于本人理解；不得为可视化提前引入复杂度、开发前端、节点画布或 Trace 平台。

## 8. Codex 权限边界与防偏移

Codex 可以在批准范围内做最小实现、离线测试、执行结果展示、静态检查、Trace 证据、解释检查、指出理解错误及只读审计。不得自行新增阶段或课程、依赖和大型目录，搭通用框架，提前实现未来阶段，引入 TikTok，替 Andy 完成预测／修改／测试，自动进入下一阶段或提交 Git。

硬规则：一课只增加一个核心概念；单课正式文件不超过 4 个、源码与测试合计尽量不超过 250 行，超出先拆课；“以后可能有用”不是加代码理由；依赖须说明当前必要性、不用的后果、标准库替代与学习负担；必须先定义问题和预测，再最小实现与验证；A7 Gate 前，线 B 中基于线 A 的 Agent 架构迁移保持冻结。不冻结与 Agent 学习无关的产品研究、业务设计、运营工作、API 申请和既有项目维护。

任何路线变更必须在本文档留下记录：为什么变、原方案为何不成立、新增复杂度、是否影响毕业目标和谁批准，不得另建规划文档。出现两个以上新概念、文件超限、通用抽象、TikTok、UI／节点平台、无法解释、只能真实模型／网络测试、核心问题未过或“先让 Codex 写完再说”时，立即停止 Lesson，只能缩小范围、删除未批准内容、恢复最小实验并重新 Gate。

## 9. 线 A 到线 B 的迁移规则

只可迁移已经通过 Gate 的一个模式：例如 A1 的 Structured Output 可用于线 B Script Schema，A2 的 Tool Calling 可用于素材查询，A5 的条件路由可用于审核返工。每次迁移必须写明业务问题、已通过概念、新增业务复杂度、输入输出、State 变化、失败点、测试和回滚。禁止整体复制本仓库、把学习代码认定为生产框架，或在线 B 补基础课。

## 10. 完成定义

Line A Core 完成的必要条件是：A0–A7 全部通过；所有核心主题评分不低于 2；能独立解释毕业项目和失败路径；能亲手修改与补测试；能拆解 `data-enrichment`；能说明 LangGraph 相比普通 Python Loop 的价值；能区分模型判断、代码规则、工具结果和人工决策；并能为线 B 输出单模式迁移设计。
