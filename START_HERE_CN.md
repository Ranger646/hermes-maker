# 从这里开始

当你希望 agent 帮你初始化一个“任务执行系统类”项目时，就使用这个仓库。

真正作为 agent 行为依据的源文件是 `AGENTS.md` 和 `START_HERE.md`。
`AGENTS_CN.md` 和 `START_HERE_CN.md` 只是给开发者阅读的中文镜像，不作为执行依据。

## 第一轮会话可以怎么说

你可以直接对 agent 说：

```text
Read AGENTS.md and START_HERE.md, then help me bootstrap a new project in projects/<project_slug>/.
```

## agent 应该做什么

1. 先运行 `python checks/sync_skills.py .`。
2. 如果 `.codex/skills/`、`.agent/skills/`、`.trae/skills/` 不存在，就创建这些目录。
3. 把 `skills/` 下所有 canonical skills 复制进去。
4. 如果目标目录里已经有同名 skill，就跳过。
5. 先让开发者说明项目需求或问题陈述。
6. 基于这份需求陈述，再一步一步梳理目标、输入、输出、约束和成功标准。
7. 如果需求不清楚、不完整或前后矛盾，必须先让开发者讲清楚。
8. 如果项目有输入数据，要求开发者把 demo 数据放进目标项目目录。
9. 读取 demo 数据，检查是否存在不清楚的字段名、字段含义、单位、编码或业务语义。
10. 只要数据含义还有不清楚的地方，就必须继续追问开发者。
11. 先使用 `skills/find-skills/SKILL.md` 查找可复用 skill 或可安装 skill。
12. 如果没有合适的 skill，且该能力值得沉淀复用，再使用 `skills/skill-creator/SKILL.md`。
13. 生成：
   - `projects/<project_slug>/AGENTS.md`
   - `projects/<project_slug>/task.md`
   - `projects/<project_slug>/spec/task.yaml`
14. 初版完成后生成一版预览测试结果；有 demo 数据就用 demo，没有就先生成 synthetic test data。
15. 用这版预览测试结果和开发者确认需求理解是否正确。
16. 把未决问题同时写进 `task.md` 和 `spec/task.yaml` 的 `clarifications_required`；在认定任务 ready 之前，把 `clarifications_required` 清空。
17. 把所有项目级资产都放在 `projects/<project_slug>/` 里面。

## 一次初始化最少要产出什么

- `projects/` 下一个具体项目目录
- 一个项目级 `AGENTS.md`
- 一个任务说明 `task.md`
- 一份作为推导基础的清晰需求陈述
- 一个带显式 `clarifications_required` 列表的机器可读任务协议 `spec/task.yaml`
- 一版基于 demo 数据或 synthetic test data 生成的预览测试结果
- 一次基于这版预览结果的需求确认
- 一份明确的“skill 复用 / skill 创建”决策结果
