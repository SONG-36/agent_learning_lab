# A0 Lesson 01 Notes

## 1. 本课目标

本课是确定性 Python 工作流练习，不是 Agent。  
只处理本地固定数据，验证“输入到输出”的完整可预测过程。

## 2. 数据结构

`LOCAL_SEARCH_INDEX` 是离线教学 fixture 字典：

- 最外层是 `dict`；
- key 是 `topic` 字符串；
- value 是该 `topic` 下的结果列表；
- 每条结果是 `dict`，包含 `title`、`url`、`score`、`summary`。

## 3. 数据流

外部输入  
→ 校验  
→ 本地查询  
→ 分数过滤  
→ 格式化  
→ 输出

## 4. 六个核心问题

- 数据从哪里进入：`run_workflow(topic)` 的参数 `topic`。
- 中间经过哪些转换：`validate_topic` 清洗、`fake_search` 查表、`filter_results` 过滤、`format_output` 重组。
- 本课没有任何步骤由模型完成。
- 所有步骤由确定性 Python 代码完成：每次输入相同会产出完全一致结果。
- 可能出现哪些输入或数据错误：空输入、纯空白输入、非字符串输入。
- 哪些测试分别证明什么行为：见测试文件的 12 项用例。

## 5. 运行前预测

我预测函数调用顺序：  
外部调用 `run_workflow(topic)`  
→ `validate_topic`  
→ `fake_search`  
→ `filter_results`  
→ `format_output`  
→ `run_workflow` 返回最终结果。

我预测输入 `"  car vacuum  "` 清理后：  
会变成 `"car vacuum"`，不会报错，因为输入本身是字符串，`validate_topic` 会使用 `strip` 去除首尾空格。

我预测查询得到的原始结果数量：  
3 条，因为 `fake_search` 只负责根据 topic 查询本地字典，不负责过滤。

我预测被过滤的结果：  
会过滤掉 1 条，即标题为 `"Low Quality Vacuum Listing"` 的结果，因为它的 `score` 为 `0.42`，低于 `0.7`。

我预测最终 `result_count`：  
2，因为原始查询得到 3 条，过滤掉 1 条，最终保留 2 条。

我预测最终每条结果包含的字段：  
每条结果包含 `title`、`url` 和 `summary`，不包含 `score`。最外层输出另外包含 `topic`、`source_type`、`result_count` 和 `results`。

我预测输入 `"   "` 时：  
输入先经过 `strip` 变成空字符串 `""`，随后 `validate_topic` 抛出 `ValueError`。

我预测输入 `"unknown topic"` 时：  
不会抛出异常。`fake_search` 返回空列表，最终返回：  

{
    "topic": "unknown topic",
    "source_type": "local_fixture",
    "result_count": 0,
    "results": []
}

## 6. Andy 本人手工修改

### 本人手工修改题

为最终输出增加：`"source_type": "local_fixture"`

- 修改的生产函数：`format_output`
- 新增输出字段：`source_type = "local_fixture"`
- 需要新增或修改测试：验证最终输出包含正确的 `source_type`
- 原因：`format_output` 负责定义最终对外输出契约；输入校验、查询和过滤函数不应承担该职责。

## 7. 关键组件影响分析

删除 `filter_results` 后，`score` 为 `0.42` 的低分结果也会进入 `format_output`。最终 `result_count` 会从 `2` 变成 `3`，与 `result_count == len(results)` 等与低分过滤相关的测试会失败。

## 运行结果对照

- 正常输入：预测与实际一致。
- 首尾空格清理：预测与实际一致。
- 原始查询结果：3 条。
- 过滤结果：过滤掉 `score` 为 `0.42` 的 1 条结果。
- 最终 `result_count`：2。
- 每条结果字段：`title`、`url`、`summary`。
- 纯空格输入：抛出 `ValueError`。
- 未知主题：返回完整的零结果结构。
- 初始单元测试：12 条全部通过。

## A0 Lesson 01 Gate

- 预测：PASS
- 离线测试：PASS
- 本人手工修改：PASS
- 本人测试修改：PASS
- 关键组件影响分析：PASS
- 理解评分：15/18（83.3%）
- 最终结果：PASS
