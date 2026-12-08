# 学习仓库初始化与进度扫描脚本

本目录存放个人仓库初始化工具，以及无需调用 LLM 的双仓确定性进度扫描工具。

计划入口：

- `init_learning_progress.py`：从课程仓库模板初始化一个独立个人仓库，不覆盖已有文件。
- `detect_learning_progress.py`：从课程仓库读取规则和周计划，从个人仓库读取状态与证据，向标准输出返回精简 JSON。
- `generate_course_tutorials.py`：从十一份阶段四列表格生成主线 32 份与强化 8 份周教程，共 280 节；原 224 节保持原结构，新增课使用任务专属边界实验与分级提示，独立考试不预给实现答案。
- `tests/`：扫描器的标准库 `unittest` 回归测试。

初始化脚本只创建个人仓库中缺失的模板文件，不覆盖已有记录。进度扫描脚本只读，不修改课程或个人仓库；课程教程生成器只更新课程仓库自己的生成目录。

运行：

```bash
python3 scripts/init_learning_progress.py --course-repo . --progress-repo ../ai-class-note
python3 scripts/detect_learning_progress.py --repo . --progress-repo ../ai-class-note
python3 scripts/detect_learning_progress.py --repo . --progress-repo ../ai-class-note --pretty
python3 -m unittest discover -s scripts/tests -v
python3 scripts/generate_course_tutorials.py --check
```

默认输出紧凑的 `progress-scan.v2` JSON；`--pretty` 仅供人工检查。输出显式区分 `course_root` 和 `progress_root`，并包含当前阶段、当前周、周计划、占位符、缺失链接、越序进展、规则/进度指纹和建议路由。

默认初始化/扫描第 1–32 周。明确选择 Super-agent 强化后，两条命令都追加同一选项：

```bash
python3 scripts/init_learning_progress.py --course-repo . --progress-repo ../ai-class-note --include-super-agent
python3 scripts/detect_learning_progress.py --repo . --progress-repo ../ai-class-note --include-super-agent
```

初始化仅补充缺失模板，不覆盖已有进度。扫描返回 `course_scope`（`core` 或 `core+super-agent`）、`total_weeks`（32 或 40）和分开的 `core_passed_weeks`、`reinforcement_passed_weeks` 指标；完成率分母使用所选范围。缺少强化计划/模板时返回 INVALID，不静默退回 32 周；新增阶段仍从最早未通过周开始。`COMPLETED` 只表示选定范围的记录满足扫描规则，主线完成不能替代专项与阶段考试的语义验收。

监督 Prompt 必须沿用相同选项，范围变化升级 FULL。新范围 Prompt 保留草稿，[本地模型回归](../prompts/progress-regression.md)与真实 Hermes 调度验收分开记录。

状态判断保持保守：脚本只能在周状态已完成、成果与验证齐全，并存在“讲师结论：通过、Teach-back 已完成、变体任务已完成”时识别为 `PASSED`。语义评审仍由 REVIEW/FULL Prompt 负责。

第 1 周第 6 节使用独立测量教程渲染，覆盖首个有效内容、总耗时、usage 缺失、失败与成本口径，不再使用通用回显代码。

课程教程生成器只写入 `learning-plan/tutorials/`，不修改阶段计划、周状态、成果或笔记。当周语言定位由生成器按[开发语言路线](../learning-plan/01-language-roadmap.md)写入每份周教程；上下文、混合检索/重排、评分复核、CI、反馈回归和基准课使用对应的实验骨架。失败复现、持久恢复/幂等、试点指标及岗位答辩也有专项骨架，避免生成无关的通用 Agent 示例。阶段表格或语言映射发生变化后先运行生成命令，再用 `--check` 验证生成文件未漂移。

## 监督决策复核

先扫描，再由可信调度器将 `progress-scan.v2` 原对象作为 scan 字段，与 selected_scope、trigger、rules_changed、scope_changed 组成 JSON，经标准输入传给 `python3 scripts/supervision_guard.py`。例子省略了扫描器中不参与路由的字段。

```json
{
  "selected_scope": "core",
  "trigger": "DAILY",
  "rules_changed": false,
  "scope_changed": false,
  "scan": {
    "schema_version": "progress-scan.v2",
    "repository_status": "VALID",
    "course_scope": "core",
    "total_weeks": 32,
    "overall_status": "IN_PROGRESS",
    "requires_full_review": true,
    "current_week": {"number": 15, "recognized_status": "READY_FOR_REVIEW"}
  }
}
```

此例输出 REVIEW。trigger 使用 INITIAL_SCAN、STAGE_EXAM、WEEKLY_REVIEW 或 DAILY。将规则指纹、范围与上一份可信快照比较，首次或缺快照按 INITIAL_SCAN。规则指纹覆盖阶段计划、工程实验、所选周公共要求、监督脚本与 Prompt。仅当本范围所有出口由讲师核实时可传 exits_verified=true。MAINTENANCE 只适用于该范围。异常输入、范围变化、冲突和阻塞优先 FULL。解析失败或脚本不可用时暂停自动分派，人工核对。

评分时再次传入同一份控制数据，并追加以下由讲师独立核实的字段。points 按原理、实现、诊断、迁移给分，required 包含适用的必修实验与阶段出口。缺分、越界或缺检查项不能放行。

```json
{
  "points": [18, 30, 22, 18],
  "checks": {
    "conflict": false, "run": true, "links": true, "failure": true,
    "teach_back": true, "variant": true, "required": true
  },
  "proposal": {
    "course_scope": "core", "total_weeks": 32,
    "result": "PASSED", "total": 88, "may_advance": true
  }
}
```

如有模型输出，只将其决策字段放入 proposal。路由核对传 route 和范围，周评审核对传范围、result、scores.total 展平为 total 和 may_advance。禁止把模型响应、个人文件或笔记合并到顶层控制字段。返回 needs_review=true 时禁止自动推进，保留冲突交讲师处理。即使复核一致也只输出建议，不回写状态。校验器不负责验证输入来源，调用方必须隔离可信数据与不可信内容。
