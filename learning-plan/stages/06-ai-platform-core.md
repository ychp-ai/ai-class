# 阶段六：AI 平台核心

周期：第 17–20 周，共约 31 小时（含 3 个独立练习日）。

目标：把前 16 周的单应用能力演进为可管理的平台控制面，完成平台边界、Agent 注册与版本、模型网关、工具/MCP 和知识库管理。

逐节学习入口：[第 17–20 周课程教程](../tutorials/README.md)。

## 本阶段语言定位

第 17–20 周以 Java 21/Spring Boot 建设模块化单体控制面，Python 继续作为已授权发布快照的 Agent 执行面。React/TypeScript 仅在管理流程需要时提供最小入口，不得复制权限或状态机真相；若 API 已能完成验收，不为展示效果提前扩充前端。职责边界见[开发语言路线](../01-language-roadmap.md)。

## 开始前应会什么

- 能运行第 16 周端到端应用，并指出模型、Prompt、Tool、KB、Workflow 和运行记录的位置。
- 能说明版本、资源归属、权限、Trace 和 Eval 为什么影响发布与排错。
- 能使用 Spring Boot、数据库迁移和 API 测试建立模块化单体骨架。

## 零基础桥接

先从单应用的四个真实痛点建立平台需求：配置无法复用、版本不可追溯、权限散落、运行不可审计。为每个痛点写出一个用户、一次失败和一个期望的平台能力，再推导控制面、执行面和资源模型，不从技术组件清单反推架构。

## 应用问题驱动的平台验收

沿用第 16 周运行/试用问题 ID 和第 17 周映射表，每周用已有测试回放至少一条相关问题，记录平台能力如何改善任务结果及残余风险。没有真实案例时明确使用故障注入，不编造需求。接口 CRUD 可用不能代替原任务的解决证据；全部既有技术与安全门禁保留。映射字段、课时取舍与证据边界见[成果标准](../06-deliverable-standards.md#产品优先的递进证据2026-11-09-修订)。

## 本阶段不要求什么

- 不要求微服务、Kubernetes、复杂消息系统、跨地域容灾或完整计费。
- 不要求先做拖拽画布；第一版坚持 API 优先和轻量管理入口。
- 不要求把业务权限、租户隔离或 Secret 管理交给 Agent 框架。

## 前测失败处理

若第 16 周应用不能复现，先修复启动、测试、Eval 和 Trace 基线；若无法解释四类单应用痛点，先为一个 Agent 配置变更做手工版本、发布、运行和回滚演练，再开始平台建模。

## 第 17 周：平台需求、领域模型与架构边界

| 日期 | 学习任务 | 当天学习建议 | 当天验收 |
| --- | --- | --- | --- |
| 周一 | 定义平台用户和核心用例 | 从第 16 周问题证据建立映射表，区分平台管理员、Agent 开发者、业务接入方和审计者；每类写具体任务，模拟/风险假设明确标注<br>相关资料：[GOV.UK Discovery Phase](https://www.gov.uk/service-manual/agile-delivery/how-the-discovery-phase-works) | 用户—任务—权限矩阵 |
| 周二 | 划定 MVP 与非目标 | 优先 API、版本和运行闭环；拖拽画布、计费和跨地域先列为非目标<br>相关资料：[GOV.UK Discovery Phase](https://www.gov.uk/service-manual/agile-delivery/how-the-discovery-phase-works) | MVP/非目标清单有理由 |
| 周三 | 设计领域对象 | 建模 Project、Agent、Version、Release、Tool、KnowledgeBase、Workflow、Run；避免直接套数据库表<br>相关资料：[Microsoft：Domain-Driven Design](https://learn.microsoft.com/azure/architecture/microservices/model/domain-analysis) | 领域关系图和不变量 |
| 周四 | 划分控制面与执行面 | 控制面管理可变配置，执行面只消费发布快照；写清调用和失败边界<br>相关资料：[AWS：Control Plane and Data Plane](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/control-planes-and-data-planes.html) | 控制面/执行面时序图 |
| 周五 | 多租户与资源归属 | 第一版可做轻量 Tenant/Project，但所有资源必须带归属且查询默认过滤<br>相关资料：[OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | 两项目隔离测试设计 |
| 周六 | 技术选型与 ADR | 对单体/微服务、同步/异步、PGVector/Qdrant 做证据化取舍，不为展示堆组件<br>相关资料：[Architecture Decision Records](https://adr.github.io/) | 至少三份 ADR |
| 周日 | 建平台骨架与健康检查 | 先完成模块边界、数据库迁移和健康接口；不提前填充所有功能；复用本周测试回填一条应用问题—平台能力—回放结果映射<br>相关资料：[Spring Modulith](https://docs.spring.io/spring-modulith/reference/) | 完成本周提交 |

### 本周提交

建议 Commit：`feat: establish ai platform domain and architecture baseline`

必须包含：用户和用例、MVP/非目标、领域模型、平台架构、信任边界、ADR、服务骨架和数据库迁移。

验收标准：每个核心资源都有归属；控制面与执行面职责清晰；在本地可启动并验证数据库和健康状态。

## 第 18 周：Agent 注册、版本、发布与回滚

| 日期 | 学习任务 | 当天学习建议 | 当天验收 |
| --- | --- | --- | --- |
| 周一 | 设计 Agent Definition | 输入输出 Schema、模型策略、Prompt 引用、工具和知识库都使用显式 ID；不要保存不可审计的大对象<br>相关资料：[JSON Schema 入门](https://json-schema.org/learn/getting-started-step-by-step) | Agent Schema 可校验 |
| 周二 | Draft 与不可变 Version | 编辑 Draft，发布时生成不可变快照；相同内容可用 Hash 识别<br>相关资料：[Semantic Versioning](https://semver.org/) | 已发布版本不可原地修改 |
| 周三 | Publish 与 Rollback | 发布前检查依赖版本和 Eval 状态；回滚切换 Release 指针而非覆盖历史<br>相关资料：[Google SRE：Release Engineering](https://sre.google/sre-book/release-engineering/) | 发布和回滚测试通过 |
| 周四 | Agent CRUD API 与并发控制 | 使用版本号或 ETag 防止覆盖更新；越权项目不能读取或修改资源<br>相关资料：[RFC 9110：条件请求](https://www.rfc-editor.org/rfc/rfc9110.html#name-preconditions) | 并发冲突和隔离测试 |
| 周五 | 配置校验与依赖解析 | 发布时确认模型、工具、知识库存在且可用；错误应定位到具体依赖<br>相关资料：[JSON Schema 入门](https://json-schema.org/learn/getting-started-step-by-step) | 无效依赖不能发布 |
| 周六 | 最小管理界面或 API 集合 | 先实现列表、详情、编辑、版本、发布和回滚；UI 可简陋但状态必须准确<br>相关资料：[OpenAPI Specification](https://spec.openapis.org/oas/latest.html) | 可完成完整管理流程 |
| 周日 | 运行两个 Agent 版本 | 用固定输入比较旧版和新版；确认 Run 记录绑定具体快照；复用本周测试回填一条应用问题—平台能力—回放结果映射<br>相关资料：[OpenAI Evals 指南](https://platform.openai.com/docs/guides/evals) | 完成本周提交 |

### 本周提交

建议 Commit：`feat: add versioned agent registry and release lifecycle`

必须包含：Agent 管理 API、版本快照、发布与回滚、项目隔离、并发更新保护、管理入口和自动测试。

验收标准：运行历史可追溯到不可变版本；回滚不删除新版；不同 Project 不可越权访问。

## 第 19 周：模型网关、路由、配额与降级

| 日期 | 学习任务 | 当天学习建议 | 当天验收 |
| --- | --- | --- | --- |
| 周一 | Provider 与 Model Alias | 业务和 Agent 引用平台别名，不直接散落供应商模型名；凭证只存 Secret 引用<br>相关资料：[Spring AI ChatClient](https://docs.spring.io/spring-ai/reference/api/chatclient.html) | 可切换别名映射 |
| 周二 | 统一请求、响应与错误 | 统一 Usage、FinishReason、ToolCall 和流式事件；保留供应商扩展字段的边界<br>相关资料：[OpenAI API Quickstart](https://platform.openai.com/docs/quickstart) | 两个 Provider 适配同一接口 |
| 周三 | 本地模型、量化与微调边界 | 运行一个本地开源模型并记录内存/显存、吞吐和量化影响；写清 RAG、Prompt 与 LoRA/PEFT 的选择条件。按 Q 对比同源两档精度，固定模板、并发和输入<br>相关资料：[Hugging Face Quantization](https://huggingface.co/docs/transformers/main/en/quantization/overview) | 本地推理实验和选型 ADR，保留两档原始测量摘要 |
| 周四 | 超时、重试、熔断与 Cache | 重试只覆盖安全错误；Cache Key 包含模型、Prompt、Tool Schema 和参数，敏感内容不跨项目复用。课后另排 C1、C2，分开测响应和前缀缓存<br>相关资料：[Resilience4j Guide](https://resilience4j.readme.io/docs/getting-started) | 故障与 Cache 隔离测试，分别给出命中证据 |
| 周五 | 路由与 Fallback | 按能力、成本、延迟和数据策略路由；Fallback 前确认 Schema、上下文和工具能力兼容<br>相关资料：[Google SRE：Handling Overload](https://sre.google/sre-book/handling-overload/) | 主模型失败可受控降级 |
| 周六 | 配额、限流与成本预算 | 同时设置请求、Token、并发和单次预算；超额返回明确业务错误。课后另排 C3，比较固定模型和受控路由<br>相关资料：[RFC 9333：RateLimit 字段](https://www.rfc-editor.org/rfc/rfc9333.html) | 超限请求不会调用模型，保留失败与重试开销 |
| 周日 | 基准与路由报告 | 复用本周实验，固定任务、输入/输出长度、硬件、并发、模型与量化版本，比较质量、首 Token 延迟、P95 总延迟、Token 和成本；本地成本单列假设，不按零元；补 RAG/Prompt/微调选型理由，不把选型等同训练经验；复用本周测试回填一条应用问题—平台能力—回放结果映射<br>相关资料：[vLLM 服务基准指标](https://docs.vllm.ai/en/stable/cli/bench/serve/) | 可复核基准与选型 ADR，完成本周提交 |

### 本周提交

必交实验 [Q](../12-engineering-labs.md#本地推理与量化)、[C1–C3](../12-engineering-labs.md#缓存与路由)。同源两档量化实测，应用与前缀缓存分别验证冷暖、版本失效与撤权，说明 KV 边界，对照固定模型和路由的质量、延迟及每成功任务完整成本。

建议 Commit：`feat: implement governed model gateway with routing`

必须包含：统一模型接口、至少两个适配器或一个真实加一个 Stub、模型别名、路由、配额、Fallback、Usage 和含硬件/并发/模型版本/首 Token 延迟/质量的基准报告；本地推理与量化实验、Prompt/RAG/微调选型 ADR。

验收标准：业务代码不依赖供应商细节；配额和隔离由代码控制；失败、降级和成本可以观测。

## 第 20 周：Tool/MCP 与知识库管理

| 日期 | 学习任务 | 当天学习建议 | 当天验收 |
| --- | --- | --- | --- |
| 周一 | Tool Registry 与版本 | Schema、风险级别、Owner、权限和版本都必填；同名工具不可悄悄换语义<br>相关资料：[MCP Tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) | 工具注册和版本 API |
| 周二 | Tool Credential 与权限 | 凭证使用引用，运行时按 Project、Agent、用户和 Scope 求交集<br>相关资料：[MCP Authorization](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization) | 无授权工具无法注入 |
| 周三 | MCP Client/Server 与授权 | 同时做最小 Server 和 Client；HTTP 方式验证资源绑定，stdio 不套用 HTTP OAuth。按 P 比较 2025-11-25 与 2026-07-28 的实连和拒绝路径<br>相关资料：[MCP 2025-11-25 Specification](https://modelcontextprotocol.io/specification/2025-11-25) | MCP 往返与拒绝案例，版本矩阵、错资源与禁止透传断言 |
| 周四 | 动态工具发现与上下文预算 | 复用第 8 周构造器，先按任务筛选已有工具再加载；区分会话状态、跨会话记忆和审计日志；对历史、工具结果、检索片段设预算，验证 Project/session 隔离及历史清理，不新增记忆数据库<br>相关资料：[LangChain Context Engineering](https://docs.langchain.com/oss/python/langchain/context-engineering) | Token/质量对比、隔离与清理测试 |
| 周五 | Knowledge Base 控制面 | 管理数据源、Chunk、Embedding、索引版本和状态；重建索引不覆盖线上版本<br>相关资料：[Spring AI ETL Pipeline](https://docs.spring.io/spring-ai/reference/api/etl-pipeline.html) | 索引版本可切换 |
| 周六 | 重排、权限与检索评测 | 复用第 10 周混合检索，在同一固定数据上只改变是否重排；重排只能排序已有候选，不能补回漏召回；ACL 在候选返回前生效，比较 Recall@K、MRR、答案质量和延迟；Query Rewrite 另作可选实验。用真实索引切换和撤权事件复验 C1<br>相关资料：[Qdrant Hybrid Queries](https://qdrant.tech/documentation/search/hybrid-queries/) | 重排收益或退化可解释，越权文档不进入候选，旧响应不会绕过新 ACL |
| 周日 | 平台核心端到端验收 | 发布一个同时使用模型、工具和知识库的 Agent，记录每项依赖版本；复用本周测试回填一条应用问题—平台能力—回放结果映射<br>相关资料：[成果与提交标准](../06-deliverable-standards.md) | 完成阶段提交 |

### 阶段提交

必交实验 [P](../12-engineering-labs.md#mcp-版本互操作)。提交两端 SDK 支持矩阵、旧新双版本实际往返与混用结果、资源与签发者拒绝、禁止透传和回滚复测，并在实际索引与 ACL 上复验 C1。

建议 Commit：`feat: complete platform tool mcp and knowledge registries`

必须包含：Tool/MCP Registry、凭证引用、Scope、MCP 示例、上下文预算与会话隔离、Knowledge Base 与索引版本、混合检索/Rerank、ACL、检索评测、Agent 依赖快照和端到端记录。

验收标准：已发布 Agent 的所有依赖可追溯；未授权工具和文档不可见；索引升级可以灰度或回滚。

## 阶段出口条件

- 缓存隔离与路由对照、MCP 双版本往返及拒绝回归均有实测证据。
- 平台控制面能够管理 Agent、模型、工具/MCP 和知识库。
- 所有可运行配置都有不可变版本和发布记录。
- 至少支持 Project 级资源隔离和基础 RBAC。
- 模型调用具备路由、配额、降级、成本和错误治理。
- Agent 运行可以追溯到模型、Prompt、工具和索引的具体版本。
- 检索和模型选型有固定条件的对照；上下文和会话不跨 Project 混用，必要信息超预算明确失败。

官方资料：[Spring AI Tool Calling](https://docs.spring.io/spring-ai/reference/api/tools.html)、[Hugging Face PEFT/LoRA](https://huggingface.co/docs/peft/main/conceptual_guides/lora)、[MCP Specification](https://modelcontextprotocol.io/specification/2025-11-25)、[MCP Authorization](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization)。保留 `2025-11-25` 兼容基线，并按 [2026-07-28 正式版](https://blog.modelcontextprotocol.io/posts/2026-07-28/)做最小互操作测试。

下一阶段：[工作流与平台治理](07-workflow-governance.md)
