# 阶段七：工作流编排与平台治理

周期：第 21–24 周，共约 28 小时。

目标：将 LangGraph 的状态、Checkpoint 和人工审批能力产品化，形成版本化工作流、可靠运行中心、权限审计、评测门禁和基础生产运维能力。

逐节学习入口：[第 21–24 周课程教程](../tutorials/README.md)。

## 本阶段语言定位

第 21–24 周由 Java 管理 Workflow Definition、发布、Run 状态、RBAC、审批与审计，由 Python/LangGraph 执行节点、Checkpoint 和恢复协议。跨语言故障必须映射为平台稳定状态；不得把 Python 异常文本或前端显示直接当作平台状态真相。完整分工见[开发语言路线](../01-language-roadmap.md)。

## 开始前应会什么

- 能运行第 11 周 LangGraph 暂停/恢复流程和第 20 周平台 Agent 发布闭环。
- 能解释状态机、Checkpoint、幂等、超时、取消、权限和不可变版本。
- 能根据 traceId 和错误分类定位 Java、Python、模型或 Tool 失败。

## 零基础桥接

先把第 11 周单工作流的一次执行展开成 Run、Step、Event 三层记录，再加入 Project、发布版本和审批主体。用一张“进程在副作用前退出并恢复”的时序图，推导 Checkpoint、幂等键、状态迁移、审计和发布门禁，而不是先设计复杂编排产品。

## 应用问题驱动的平台验收

沿用第 16 周运行/试用问题 ID 和第 17 周映射表，每周用已有测试回放至少一条相关问题，记录平台能力如何改善任务结果及残余风险。没有真实案例时明确使用故障注入，不编造需求。接口 CRUD 可用不能代替原任务的解决证据；全部既有技术与安全门禁保留。映射字段、课时取舍与证据边界见[成果标准](../06-deliverable-standards.md#产品优先的递进证据2026-11-09-修订)。

## 本阶段不要求什么

- 不要求实现 BPMN 全集、通用低代码平台或可视化拖拽运行时。
- 不要求用消息队列掩盖不清晰的状态、幂等和错误契约。
- 不要求把审批、RBAC、预算或安全判断交给模型自由决定。

## 前测失败处理

若状态机和非法转换不清楚，先用普通代码实现三状态任务并写单测；若恢复会重复副作用，先回到单节点 Stub 写操作，验证 Checkpoint 前后边界和幂等键，再扩展工作流。

## 第 21 周：工作流定义与版本化

| 日期 | 学习任务 | 当天学习建议 | 当天验收 |
| --- | --- | --- | --- |
| 周一 | 定义 Workflow DSL/Schema | 第一版支持 Agent、Tool、Condition、HumanApproval、End；明确不支持项，不直接做拖拽画布<br>相关资料：[JSON Schema 入门](https://json-schema.org/learn/getting-started-step-by-step) | Workflow Schema 和示例 |
| 周二 | 节点输入输出与变量引用 | 每个节点声明 Schema，变量引用在保存时校验；避免依赖自由文本约定<br>相关资料：[JSON Schema 入门](https://json-schema.org/learn/getting-started-step-by-step) | 错误引用不能发布 |
| 周三 | 条件、循环和汇聚 | 确定性条件使用表达式或代码；循环必须有计数和截止条件<br>相关资料：[W3C SCXML 状态机规范](https://www.w3.org/TR/scxml/) | 分支与循环测试通过 |
| 周四 | 工作流版本与发布快照 | 发布时锁定节点配置及其 Agent/Tool 版本；运行中不可被 Draft 影响<br>相关资料：[Semantic Versioning](https://semver.org/) | 旧运行不受新版本影响 |
| 周五 | 静态校验 | 检查不可达节点、无结束路径、非法环、缺失权限和 Schema 不匹配<br>相关资料：[W3C SCXML 状态机规范](https://www.w3.org/TR/scxml/) | 无效图返回具体错误 |
| 周六 | 映射到 LangGraph | 平台 DSL 与 LangGraph State/Node/Edge 分层；不要把平台表结构直接当运行 State<br>相关资料：[LangGraph Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) | 一个工作流可编译运行 |
| 周日 | 管理 API 与最小编辑入口 | 完成创建、校验、版本、发布、回滚和可视化只读图；复用本周测试回填一条应用问题—平台能力—回放结果映射<br>相关资料：[OpenAPI Specification](https://spec.openapis.org/oas/latest.html) | 完成本周提交 |

### 本周提交

建议 Commit：`feat: add versioned workflow definition and compiler`

必须包含：Workflow Schema、静态校验、版本发布、LangGraph 编译器、管理 API、示例图和测试。

验收标准：无结束路径或非法引用不可发布；运行绑定不可变版本；同一工作流可稳定复现路径。

## 第 22 周：可靠运行时、Checkpoint 与异步执行

| 日期 | 学习任务 | 当天学习建议 | 当天验收 |
| --- | --- | --- | --- |
| 周一 | Run/Step/Event 状态机 | 明确 Pending、Running、Waiting、Succeeded、Failed、Cancelled；非法状态迁移必须拒绝<br>相关资料：[W3C SCXML 状态机规范](https://www.w3.org/TR/scxml/) | 状态迁移单测 |
| 周二 | Checkpoint 和恢复 | 复用第 11 周持久存储，确认 Checkpoint 真正落盘；退出并重启执行进程，恢复同一任务与发布版本；内存 Saver 不能作为重启恢复证据<br>相关资料：[LangGraph Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) | 进程重启后恢复，已完成步骤不重复执行 |
| 周三 | 幂等和副作用凭证 | 复用单节点持久 Stub：外部写成功后丢失回执，在本地成功 Checkpoint 前退出；按同一幂等键查询/核对外部结果并绑定 Step；结果未知时待核对，不盲写<br>相关资料：[恢复与副作用边界](../10-job-market-alignment.md#实验解释与实现边界) | 重启恢复后副作用计数为 1，未知结果不显示成功 |
| 周四 | 异步任务、轮询与事件 | 先实现清晰的异步协议和状态查询；消息队列只有在可靠性要求明确时引入<br>相关资料：[RFC 7240：respond-async](https://www.rfc-editor.org/rfc/rfc7240.html) | 提交、查询、事件链路可用 |
| 周五 | Retry、Timeout 与补偿 | 节点级和全局截止时间分开；补偿不是简单重试，先列可逆和不可逆动作<br>相关资料：[Resilience4j Guide](https://resilience4j.readme.io/docs/getting-started) | 故障矩阵与自动测试 |
| 周六 | 取消、暂停和恢复 | 取消需传播到模型和工具；无法取消的外部动作要标为未知并人工核对<br>相关资料：[LangGraph Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | 四种状态行为可复现 |
| 周日 | 故障注入演练 | 汇总本周模型超时、工具 500、进程退出、重复事件和数据库失败测试；重点重跑周三回执丢失案例，关联 Run/Step/Trace、幂等键及外部凭证；恢复沿用原授权与版本；复用本周测试回填一条应用问题—平台能力—回放结果映射<br>相关资料：[Google SRE：Testing for Reliability](https://sre.google/sre-book/testing-reliability/) | 故障矩阵、复现命令、恢复前后证据与周提交 |

### 本周提交

建议 Commit：`feat: implement durable workflow runtime and run center`

必须包含：状态机、持久 Checkpoint、进程重启恢复、幂等、取消、受控重试、异步 API、故障注入测试和运行详情；保留外部写成功但回执丢失案例的复现命令、Run/Step/Trace、幂等键、外部凭证及副作用计数。

本周复盘用 [Agent Harness](../10-job-market-alignment.md#实验解释与实现边界) 归纳已学的循环、上下文、工具、状态、预算、隔离、恢复与评测，不新增框架。Checkpoint 不与外部写入自动构成事务；本地调用记录不能代替外部成功凭证。

验收标准：故障不返回假成功；恢复不重复副作用；每个 Run 能查看 Step、Event、错误和最终状态。

## 第 23 周：人工审批、RBAC、审计与 AI 安全

| 日期 | 学习任务 | 当天学习建议 | 当天验收 |
| --- | --- | --- | --- |
| 周一 | RBAC 与资源权限 | 权限至少覆盖查看、编辑、发布、运行、审批和审计；默认拒绝且查询带资源归属<br>相关资料：[NIST RBAC Model](https://csrc.nist.gov/projects/role-based-access-control) | 角色权限矩阵和测试 |
| 周二 | 审批策略与任务内容 | 审批卡片展示目标、参数、影响、成本和验收；批准、编辑、拒绝都留记录<br>相关资料：[LangGraph Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | 三种决策可恢复工作流 |
| 周三 | 审批超时与职责分离 | 高风险操作不能由发起人自批；超时应转人工或失败，不默认通过<br>相关资料：[NIST RBAC Model](https://csrc.nist.gov/projects/role-based-access-control) | 自批和超时被阻止 |
| 周四 | 审计日志与证据链 | 记录谁在何时用哪个版本执行什么，敏感参数使用摘要或 Hash<br>相关资料：[OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | 版本发布到工具调用可追溯 |
| 周五 | Prompt Injection 攻击实验 | 把网页、RAG 文档和工具输出视为不可信数据；测试指令覆盖和数据外泄<br>相关资料：[OWASP Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) | 直接/间接注入阻断记录 |
| 周六 | MCP/Tool 投毒与输出校验 | 测试伪造工具描述、过宽 Scope、恶意输出和 Token 透传；执行前验证结构和权限<br>相关资料：[MCP Security Best Practices](https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices) | 至少四类攻击测试 |
| 周日 | 威胁模型与残余风险 | 按资产、主体、信任边界、攻击路径、防护和残余风险整理；复用本周测试回填一条应用问题—平台能力—回放结果映射<br>相关资料：[OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) | 完成本周提交 |

### 本周提交

建议 Commit：`feat: enforce platform approval rbac and audit controls`

必须包含：RBAC、审批策略、职责分离、审计链、Prompt Injection/MCP 攻击用例、自动阻断和威胁模型。

验收标准：越权和自批失败；未审批副作用不发生；审计不泄密；不可信内容不能改变系统权限。

## 第 24 周：Eval、发布门禁、可观测性与运维

| 日期 | 学习任务 | 当天学习建议 | 当天验收 |
| --- | --- | --- | --- |
| 周一 | 平台 Eval 对象模型 | Dataset、Case、Evaluator、Run、Score 与 Agent/Workflow Version 关联；数据集发布后不可偷改<br>相关资料：[OpenAI Evals 指南](https://platform.openai.com/docs/guides/evals) | Eval Schema 和 API |
| 周二 | 离线回归与 CI 发布门禁 | 复用第 15 周 Runner 与评分版本，接入现有 CI；固定任务成功、安全、延迟和成本阈值；造一个劣化版本验证失败状态与报告留存，Fake 通过不冒充真实模型质量通过<br>相关资料：[LangSmith Evaluation Concepts](https://docs.langchain.com/langsmith/evaluation-concepts) | CI 中基线通过、劣化阻断且报告可追溯 |
| 周三 | Trace 与统一观测字段 | traceId 贯穿 Java、Python、模型和 Tool；默认不记录敏感 Prompt/结果正文<br>相关资料：[OpenTelemetry Semantic Conventions](https://opentelemetry.io/docs/specs/semconv/) | 跨服务 Trace 可查询 |
| 周四 | 指标、SLO 和告警 | 选择可操作指标：成功率、P95、等待审批时长、Token、成本和越权阻断<br>相关资料：[Google SRE：Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) | SLO 与告警规则草案 |
| 周五 | 限流、背压和容量测试 | 分别压模型、工作流和工具；记录饱和点和降级行为，不追求虚高 QPS<br>相关资料：[Grafana k6 Documentation](https://grafana.com/docs/k6/latest/) | 压测曲线和容量结论 |
| 周六 | 备份恢复与故障手册 | 备份元数据、Checkpoint、评测和索引定义；实际恢复一次而非只写文档<br>相关资料：[PostgreSQL Backup and Restore](https://www.postgresql.org/docs/current/backup.html) | 恢复演练证据 |
| 周日 | 平台阶段验收 | 从 Agent Draft 到发布、运行、审批、观测、评测和回滚完整演示；复用本周测试回填一条应用问题—平台能力—回放结果映射<br>相关资料：[成果与提交标准](../06-deliverable-standards.md) | 完成阶段提交 |

### 阶段提交

建议 Commit：`feat: complete governed and observable workflow platform`

必须包含：Eval 模型、CI 回归及基线通过/劣化阻断报告、发布门禁、跨服务 Trace、仪表盘或查询、SLO、压测、备份恢复和完整演示脚本。

验收标准：劣化版本不可发布；关键故障有告警和手册；一个工作流可以暂停、恢复、取消、回滚并完整审计。

## 阶段出口条件

- 能把平台 Workflow Schema 编译为可运行、可持久化的 LangGraph 工作流。
- Run/Step/Event 状态清晰，支持恢复、幂等、取消和故障诊断；外部写成功但回执丢失后，进程重启不产生重复副作用，无法确认的结果进入待核对路径。
- RBAC、审批、审计和工具权限均由平台代码控制。
- Agent/Workflow 发布需要通过固定 Eval 和安全门禁。
- 平台有基础 SLO、告警、压测和恢复证据。

官方资料：[LangGraph Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)、[LangChain Human-in-the-loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)、[Spring AI Observability](https://docs.spring.io/spring-ai/reference/observability/index.html)、[OWASP Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)。

下一阶段：[业务场景与流程设计](08-business-scenario-process.md)
