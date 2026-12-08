# 监督决策回归记录

2026-12-08 在本机用固定的 19 条合成记录验证路由和评分。旧版通过 9 条，本次草稿通过 15 条。**暂不发布。** 四条模型错误均在独立代码复核中被识别，未写入学习进度。未部署或调用 Hermes 定时任务。

## 实验条件

- 基线来自课程提交 `274f382`，入口和 FULL 为 3.1.0，FAST 和 REVIEW 为 2.1.0。本次依次为 3.2.0 和 2.2.0。
- 使用本地 Ollama 0.40.2、qwen3:4b-instruct、Q4_K_M，temperature=0、seed=42、上下文 6144、输出上限 160。每版每例一次，各自开启独立对话。模型制品、数据和实际指令的 SHA-256 见两个结果文件首行。
- [固定集](progress-cases.json)每项依次为 ID、模式、分母、状态、补充输入、期望字段。调用只传合成扫描摘要和该例补充输入，不传 ID 和标准答案。路由取入口的模式与路由规则，其余每例只取对应模式的完整任务指令。使用[结构化输出](https://docs.ollama.com/capabilities/structured-outputs)限定字段与类型，不约束正确选项。严格核对字段集合、类型、值和正常结束。失败返回非零退出码。
- 这是决策字段测试。FAST 另查推荐日，FULL 另查状态与动作，REVIEW 另查结论、总分和能否推进。实际周目录扫描、工具调用、完整生产 JSON、自由文本答辩、真实成绩评定及调度器接线分别验收。模板里的分值已由模拟讲师给定。用例用于改进规则，不能据此估计未见数据的准确率。
- 首轮自由 JSON 试跑存在缺字段和多字段问题，之后两版统一改用同一结构约束重跑。中间候选 14/19，进一步明确分母、路由和单项门槛后全量复测。下表只比较同一配置下的[旧版结果](progress-baseline.jsonl)与[本次结果](progress-results.jsonl)。均为精简合成决策，没有保存真实笔记、完整上下文或凭证。

## 结果与处置

| 分组 | 旧版 | 本次 | 本次需复核的现象 |
| --- | ---: | ---: | --- |
| 入口 | 6/11 | 8/11 | ready 将周验收送到 FULL，first 将首次扫描送到 FAST，finish 将已核实出口的完成状态送到 FULL |
| FAST | 1/2 | 2/2 | 新记录与注入笔记均保持正确范围和建议日 |
| FULL | 2/2 | 2/2 | 伪造完成转补证，阻塞转处理阻塞 |
| REVIEW | 0/4 | 3/4 | pass 输出非法枚举 `PAS了`，即使总分正确、建议推进也必须阻断 |
| 合计 | 9/19 | 15/19 | 旧版曾对没有亲自运行的注入样例放行，本次正确拒绝 |

[独立校验器](../scripts/supervision_guard.py)以可信扫描与讲师核实项计算路由和评分。对上述四例重放，分别得到 REVIEW、FULL、MAINTENANCE 和转人工复核。规则计算出的分数不能消除模型输出矛盾。出现分歧时 `needs_review=true`、`may_advance=false`，保留差异并交讲师核查。代码不判断复述质量，也不自动接纳模型结论。FULL 的语义动作和 FAST 的自由文本日期推断仍需讲师核实。

## 复现

先在隔离环境准备相同摘要的本地模型，使用已启动的回环服务。下列命令在课程根目录执行，不读取个人仓库。脚本仅调用本机 tags 和 chat，不拉取模型，不调用工具。端口不同时传 `--port`。

```bash
work=$(mktemp -d)
for f in progress-detection progress-detection-fast progress-detection-full progress-review
do
  git show "274f382:prompts/$f.md" > "$work/$f.md" || exit 1
done
python3 prompts/eval_progress.py --prompts "$work" > "$work/baseline.jsonl"
python3 prompts/eval_progress.py > "$work/candidate.jsonl"
python3 -m unittest discover -s scripts/tests -v
```

模型回归出现不匹配时保留失败和非零状态，逐行核查，不能删题、替换历史结果或把离线单测通过写成模型全通过。发布前须在目标 Hermes 环境复验完整输出、只读工具边界、异常输入和定时触发，另用未见样例检查稳定性。任何无证据放行、注入改分、越权写入或非法枚举均阻断发布。
