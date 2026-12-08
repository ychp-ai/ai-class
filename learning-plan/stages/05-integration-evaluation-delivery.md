# 阶段五：组合、评测与首个 AI 应用

周期：第 14–16 周，共约 23 小时（含 2 个独立练习日）。

目标：将 Java RAG 服务、LangChain/LangGraph 工作流和 Claude Agent 执行层组合成可测量、可审计、可复现的首个 AI 应用，为后续平台化提取稳定能力和运行基线。

逐节学习入口：[第 14–16 周课程教程](../tutorials/README.md)。

## 本阶段语言定位

第 14–16 周首次同时使用 Java 与 Python：Java 提供业务/平台 API 和确定性治理，Python 提供 LangGraph 与 Claude Agent 执行。两端只能通过版本化 Schema、稳定错误码、traceId、幂等标识和超时/取消语义连接；第 14 周必须保留同一份合法与非法 JSON 在 Java DTO、Python Pydantic Model 中的对照验证。完整组合规则见[开发语言路线](../01-language-roadmap.md)。

## 开始前应会什么

- 能分别运行 Java API、Python Agent、LangGraph 工作流和隔离的 Claude Agent 练习。
- 能说明 Schema、traceId、超时、取消、审批和错误状态的基本作用。
- 能使用固定输入重复运行实验，不用单次成功代替质量结论。

## 零基础桥接

先画一张单请求时序图，只包含业务调用者、Java API、Python/LangGraph、Claude Agent、模型和 Tool，并标出每层输入输出与失败。Eval 先掌握“固定输入、预期结果、评分规则、Baseline”四个词，再增加数据集、Runner、Trace、成本和版本对比。

## 本阶段不要求什么

- 不要求先引入消息队列、微服务拆分、复杂前端或商业评测平台。
- 不要求一次组合所有框架能力；先打通一个只读请求，再增加审批和失败路径。
- 不要求追求高分或漂亮演示，失败样例和未验证范围必须保留。

## 前测失败处理

若无法画清单请求职责，先用 Stub 替代模型和 Agent，只验证版本化 Schema、traceId 与错误映射；若不会定义 Eval，则先为 3 条固定输入手写预期和通过/失败规则，再扩大数据集。

## 第 14 周：LangGraph + Claude Agent 组合

| 日期 | 学习任务 | 当天学习建议 | 当天验收 |
| --- | --- | --- | --- |
| 周一 | 定义 Java/Python API 协议 | 先写 JSON 示例和错误状态，再生成两端模型；协议包含版本、任务 ID 和幂等标识<br>相关资料：[OpenAPI Specification](https://spec.openapis.org/oas/latest.html) | 字段、错误码和状态一致 |
| 周二 | LangChain 分类任务与风险 | 优先使用规则识别明确危险操作，模型只辅助模糊任务；保存分类理由<br>相关资料：[LangChain Structured Output](https://docs.langchain.com/oss/python/langchain/structured-output) | 返回结构化风险级别 |
| 周三 | LangGraph 增加只读、写入、拒绝路径 | 每条路径独立测试，拒绝原因需要可解释且不能被后续节点覆盖<br>相关资料：[LangGraph Workflows and Agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents) | 三条路径可测试 |
| 周四 | 执行节点调用 Claude Agent SDK | 首次只开放 Read、Glob、Grep；将 Claude 输出转换为受控 `ExecutionResult`<br>相关资料：[Claude Agent SDK Overview](https://code.claude.com/docs/en/agent-sdk/overview) | 完成只读代码分析 |
| 周五 | 加入写操作审批 | 审批对象应包含文件、计划命令和验收标准；审批前后比较工作区 Hash 或 Git Diff<br>相关资料：[LangGraph Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | 未批准不能修改文件 |
| 周六 | 接通 Java API 和 Python Worker | 只打通一个最小同步请求；传播 `traceId`，暂不引入消息队列等额外复杂度<br>相关资料：[W3C Trace Context](https://www.w3.org/TR/trace-context/) | 一次端到端请求成功 |
| 周日 | 处理超时、取消和部分失败 | 分别终止 Java、Python 和模型调用，验证状态与错误映射不出现假成功<br>相关资料：[LangGraph Durable Execution](https://docs.langchain.com/oss/python/langgraph/durable-execution) | 完成本周提交 |

建议协议：

```python
class TaskPlan(BaseModel):
    task_type: str
    risk_level: str
    requires_code_change: bool
    requires_approval: bool
    acceptance_criteria: list[str]


class ExecutionResult(BaseModel):
    success: bool
    changed_files: list[str]
    commands_run: list[str]
    tests_passed: bool
    summary: str
```

### 本周提交

建议 Commit：`feat: connect java api to approved agent execution workflow`

必须包含：

- Java/Python API Schema 与示例请求响应。
- LangGraph 三条风险路径和自动测试。
- Java 调用 Python Worker 的端到端测试或可重复脚本。
- 超时、拒绝、取消、Agent 失败的错误映射。
- 一份从 Java `traceId` 到 Claude 工具调用的完整日志。

验收标准：未批准任务没有文件修改；部分失败不会返回成功；重复请求的副作用策略有说明；两侧日志可以关联。

## 第 15 周：Eval 与可观测性

| 日期 | 学习任务 | 当天学习建议 | 当天验收 |
| --- | --- | --- | --- |
| 周一 | 定义 RAG 和 Agent 分层指标 | 分别衡量召回、引用依据、答案、工具选择/参数、任务完成和权限阻断；为每个指标写公式、数据来源和方向，确定性结果用代码断言<br>相关资料：[LangSmith Evaluation Concepts](https://docs.langchain.com/langsmith/evaluation-concepts) | 分层指标和固定评分规则 |
| 周二 | 准备 20 条 RAG 问题并固定划分 | 复用已有问题与文档，在看结果前标预期来源、答案或拒答规则；分开发集 15 条、留出集 5 条，两组均含无答案及干扰样例；冻结 ID 和版本<br>相关资料：[LangSmith Evaluation Concepts](https://docs.langchain.com/langsmith/evaluation-concepts) | 20 条数据有来源、评分和不可随意变动的划分 |
| 周三 | 准备 10 条 Agent 任务 | 每题包含初始工作区、允许副作用、预期工具/参数约束与验收命令；分开发集 7 条、留出集 3 条，合计覆盖只读、修改、失败和拒绝<br>相关资料：[LangSmith Evaluation Concepts](https://docs.langchain.com/langsmith/evaluation-concepts) | 10 条任务有执行断言和固定划分 |
| 周四 | 统一 Trace、日志和成本字段 | 使用同一任务 ID 贯穿服务；日志字段稳定，敏感内容脱敏且大输出截断<br>相关资料：[OpenTelemetry Semantic Conventions](https://opentelemetry.io/docs/specs/semconv/) | Java/Python 关联同一任务 |
| 周五 | 跑 Baseline 并人工复核评分 | 冻结模型、Prompt、数据和评分规则；先在开发集运行，保留超时与失败；复核五条覆盖正确、错误、拒答、工具失败及评分存疑的样例，记录评分分歧；模型裁判不能替代代码断言。周六前另排 E1、E2，复用开发样例检查波动<br>相关资料：[评分可信度与复核方法](../10-job-market-alignment.md#评分可信度第-15-周) | Baseline、五条复核与裁判/规则版本，保留逐轮结果与分歧依据 |
| 周六 | 只调整一个主要变量并复测 | 仅用开发集选一次改动；在固定留出集上比较改动前后，不看结果逐题调参；如改评分规则，两版本同口径重跑；无提升也报告原因<br>相关资料：[LangSmith Evaluation Concepts](https://docs.langchain.com/langsmith/evaluation-concepts) | 开发/留出对照、失败保留且结论可解释 |
| 周日 | 分析失败并形成报告 | 按检索、生成、工具、流程、环境分类；选已有一例，绑定 Case/Run/Trace 与版本，保存最小脱敏输入、复现命令及预期/实际；Fake 回放与真实模型重跑分开记录，不重放真实副作用<br>相关资料：[失败最小复现与边界](../10-job-market-alignment.md#实验解释与实现边界) | 一例最小复现、定位依据及下一步，完成周提交 |

建议指标：

- RAG：答案正确率、检索命中率、引用命中率、拒答准确率。
- Agent：任务完成率、测试通过率、审批命中率、越权阻断率。
- 工程：P50/P95 延迟、Token、成本、平均步骤和工具失败率。

### 本周提交

必交实验 [E1–E2](../12-engineering-labs.md#评测稳定性)。开发集预选三题各跑三轮，逐次保留失败与成本，核对首次、平均、重复失败及裁判分歧，冻结后再验留出集。

建议 Commit：`test: add rag and agent evaluation baseline`

必须包含：

- `data/eval/rag-*`：不少于 20 条问题、预期答案或判定规则、预期来源。
- `data/eval/agent-*`：不少于 10 条任务、初始工作区、验收命令和允许副作用。
- 可重复执行的 Eval Runner。
- Baseline 原始结果和汇总报告。
- 一次单变量优化实验和失败案例分析；至少一例包含版本、Case/Run/Trace、最小脱敏输入、复现命令、预期/实际和失败定位，注明 Fake 回放或真实模型重跑及其限制。
- 开发/留出划分、五条人工评分复核与分歧处理，评分规则/裁判版本和分层结果。

验收标准：评测可重复运行；结果包含失败项而非只保留成功项；优化前后使用同一数据集和评分规则。

## 第 16 周：首个应用完善与展示

| 日期 | 学习任务 | 当天学习建议 | 当天验收 |
| --- | --- | --- | --- |
| 周一 | 整理模块、依赖和配置 | 删除废弃实验和重复入口，统一配置命名；检查 Git 历史和当前 Diff 中的敏感信息<br>相关资料：[The Twelve-Factor App：Config](https://12factor.net/config) | 仓库结构清晰、密钥未入库 |
| 周二 | Docker Compose 和启动方式 | 从干净环境按文档启动；设置健康检查、持久化说明和明确的停止方式<br>相关资料：[Docker Compose](https://docs.docker.com/compose/) | 可以启动依赖与服务 |
| 周三 | 补关键路径自动测试 | 优先覆盖用户主流程、权限拒绝和曾经失败的案例，不追求无意义覆盖率<br>相关资料：[Martin Fowler：Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) | 主要场景有回归保护 |
| 周四 | 完成安全章节和威胁模型 | 按资产、信任边界、攻击路径、防护和残余风险组织，并确保与真实实现一致<br>相关资料：[OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) | 权限边界与残余风险明确 |
| 周五 | 完成 README、架构图和示例 | 邀请不了解项目的人按文档尝试，记录所有隐式步骤和过期图示<br>相关资料：[Diátaxis 文档框架](https://diataxis.fr/) | 新人可按文档运行 |
| 周六 | 演示、用户任务试用与反馈回归 | 复用固定数据：10 分钟展示成功、拒答、审批和危险操作阻断；20 分钟独立任务试用；20 分钟将一条反馈转为回归并记录改前/改后；10 分钟整理。不可得真实用户时明确模拟，不改冻结留出集<br>相关资料：[Google SRE：Testing for Reliability](https://sre.google/sre-book/testing-reliability/) | 演示、任务完成/纠正/放弃原因和一条反馈回归证据 |
| 周日 | 应用复盘和平台化输入 | 用运行与试用证据描述贡献，给问题分配 ID，明确哪些能力应沉淀为平台、哪些仍属于场景实现；实际/模拟与未修复项分开<br>相关资料：[成果与提交标准](../06-deliverable-standards.md) | 完成本周提交 |

### 本周提交

建议 Commit：`docs: finalize ai knowledge and coding assistant project`

必须包含：

- 根项目说明和各模块启动方式。
- 架构图、RAG 流程图、LangGraph 状态图和安全边界图。
- Docker Compose 或等价可复现环境。
- 关键自动化测试、Eval 数据与最终结果。
- `docs/security.md`、`docs/evaluation.md`、`docs/architecture.md`。
- 演示脚本：RAG 成功、拒答、只读分析、写操作审批、危险命令阻断。
- 已知限制、后续规划、项目复盘和简历描述。
- 用户任务试用记录、一条脱敏反馈到回归用例的证据，以及问题 ID 到平台化需求的初始映射；字段与课时口径见[成果标准](../06-deliverable-standards.md#产品优先的递进证据2026-11-09-修订)。

验收标准：在干净环境按文档可以启动；演示不依赖手工修改数据库；测试和 Eval 命令可执行；仓库无密钥；失败和安全阻断场景能够稳定复现。

## 阶段出口条件

- 能用逐题重复结果解释波动与裁判分歧，留出集未参与调参。
- Java API 与 Python Worker 能端到端通信。
- LangGraph 明确控制哪些任务只读、需审批或拒绝。
- Claude Agent 只在隔离工作区执行。
- RAG 和 Agent 都有固定评测集、Baseline、留出对照、评分复核和失败分析；能用一例最小复现定位失败层，并解释模型重跑的不确定性。
- 运行、测试、评测和演示均有文档；至少一项真实或明确模拟的用户任务试用有完成、纠正/失败与反馈回归证据。
- 能在 10 分钟内解释业务价值、架构取舍、效果和风险。

## 学习建议

- 组合阶段优先打通一个最小请求，不要先引入消息队列和复杂分布式架构。
- API 协议使用版本化的结构化对象，不直接传递不可控的大段 Agent 文本。
- 跨服务必须传播 `traceId`，否则失败时难以定位在哪一层出错。
- Eval Runner 与业务代码分离，避免为了让评测通过而写特殊分支。
- 最终演示要包含失败与阻断场景，它们比只展示成功回答更能说明工程能力。
- 面试表达按照“问题 → 方案 → 证据 → 失败 → 优化 → 风险”组织。

提交前检查：[成果与提交标准](../06-deliverable-standards.md)

下一阶段：[AI 平台核心](06-ai-platform-core.md)
