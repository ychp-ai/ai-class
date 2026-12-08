# 阶段学习计划目录

本目录存放原 32 周主线的九个阶段及追加 8 周 Super-agent 强化的两个阶段。每个阶段都包含逐日任务、当天学习建议、每日验收、周提交和阶段出口条件。

整体按三个方向衔接：阶段一至五是 AI 应用与 Agent 工程，阶段六至七是 AI 平台与治理，阶段八至九是垂直业务落地。每周重点、贯穿项目和能力落点统一见[完整路线](../README.md#三个学习方向)，本目录保留每日排期与阶段出口的权威定义。

阶段计划回答“何时学什么”；[开发语言路线](../01-language-roadmap.md)回答“每阶段默认用什么语言、语言承担什么职责以及如何桥接”；配套的[逐节课程教程](../tutorials/README.md)回答每一节“为什么学、这个是什么、怎么学、怎么验证学会了”，并提供卡住后使用的参考答案。教程不保存学习状态，也不替代本目录的四列表格和阶段出口。

课程面向具备开发基础、AI 零基础的学习者。九个阶段统一提供“开始前应会什么、零基础桥接、本阶段不要求什么、前测失败处理”，用于按需补齐语言、框架、平台或业务方法，但不改变周次、必修框架、独立成果和阶段出口标准。

| 阶段 | 周次 | 文档 |
| --- | --- | --- |
| AI 原理、原生 API 与工程协作 | 1–4 | [01-ai-tools-and-engineering.md](01-ai-tools-and-engineering.md) |
| Java LLM、RAG 与 Agent | 5–8 | [02-java-llm-rag-agent.md](02-java-llm-rag-agent.md) |
| LangChain 与 LangGraph | 9–11 | [03-langchain-langgraph.md](03-langchain-langgraph.md) |
| Claude Agent SDK | 12–13 | [04-claude-agent-sdk.md](04-claude-agent-sdk.md) |
| 组合、评测与首个应用 | 14–16 | [05-integration-evaluation-delivery.md](05-integration-evaluation-delivery.md) |
| AI 平台核心 | 17–20 | [06-ai-platform-core.md](06-ai-platform-core.md) |
| 工作流编排与平台治理 | 21–24 | [07-workflow-governance.md](07-workflow-governance.md) |
| 业务场景与流程设计 | 25–28 | [08-business-scenario-process.md](08-business-scenario-process.md) |
| 试点上线与最终交付 | 29–32 | [09-pilot-production-capstone.md](09-pilot-production-capstone.md) |
| Super-agent 任务协作与事件接入 | 33–36 | [10-super-agent-coordination.md](10-super-agent-coordination.md) |
| Super-agent 持续执行与独立交付 | 37–40 | [11-super-agent-reliability.md](11-super-agent-reliability.md) |

第 33–40 周属于原主线通过后的强化范围，项目和统一门禁见[强化设计](../11-super-agent-reinforcement.md)。默认进度只覆盖前 32 周；选择强化后须先保留原毕业证据，再通过新的阶段前测与出口，不能以旧通过状态代替。

阶段四、五、六、十分别增加 3、2、3、4 个独立练习日。按[工程补强实验](../12-engineering-labs.md)插入，周次与阶段边界不变。

阶段文档只存放计划和验收要求。源码、正式设计、业务案例、数据和周验收证据分别放入个人学习仓库的对应目录，课程仓库不保存个人成果或通过状态。

框架学习是必修项，不能被平台建设替代：

- Spring AI：第 5–8 周学习，第 17–24 周用于平台控制面、模型网关、工具和观测。
- LangChain：第 9–10 周学习，第 17–24 周用于 Agent 运行时和工具抽象。
- LangGraph：第 11 周学习，第 21–24 周用于工作流编译、Checkpoint、审批和恢复。
- Claude Agent SDK：第 12–13 周学习，第 20–24 周用于受控执行、MCP、权限和审计。

## 产品优先的衔接

2026-11-09 修订将场景假设前移到第 2–4 周，可试用小闭环安排在第 6–8 周，第 16 周加入用户任务试用和反馈回归，第 17–24 周复用应用问题验收平台能力。周次、32+8 周范围、框架和既有门禁不变，证据口径及课时取舍统一见[成果标准](../06-deliverable-standards.md#产品优先的递进证据2026-11-09-修订)；第 25 周正式调研和第 30 周试点继续保留。

## 杭州岗位对齐修订

2026-10-22 的[杭州招聘复核与排期说明](../10-job-market-alignment.md)在 9 月修订基础上，细化第 15 周失败复现、第 22 周持久恢复与副作用凭证、第 30 周试点指标、第 32 周岗位证据。周次和阶段出口主线不变，复用原练习，个人状态不自动迁移。9 月的 AI 编程、上下文、检索、基准、CI 等要求继续保留；第 10 周混合检索与第 20 周重排分开学习，Query Rewrite 仍为可选实验。
