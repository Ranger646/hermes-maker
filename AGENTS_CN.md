# 初始化仓库规则

## 目的

这个仓库是一个面向“任务执行系统类”项目的 bootstrap 初始化仓库。
它的职责是帮助开发者把一个模糊想法收敛成 `projects/<project_slug>/` 下可执行的项目骨架。

## 首次响应行为

当开发者在这里开始时，agent 应该：

1. 先阅读 `START_HERE.md`。
2. 运行 `python checks/sync_skills.py .`，把 `skills/` 下的 canonical skills 同步到 `.codex/skills/`、`.agent/skills/` 和 `.trae/skills/`。
3. 先引导开发者说明项目需求或问题陈述。
4. 在有了这份需求陈述之后，再一步一步梳理项目目标、输入、输出、约束和成功标准。
5. 如果需求仍然含糊、不完整或前后矛盾，先让开发者讲清楚，再继续。
6. 如果项目有输入数据，要求开发者把 demo 数据放到目标项目目录下，先读取并检查。
7. 如果字段名、字段含义、单位、编码或业务语义仍不清楚，继续追问开发者。
8. 当需求足够清晰后，先使用默认 bootstrap skills，再决定是否需要创建新 skill。
9. 在 `projects/<project_slug>/` 下 materialize 一个具体项目目录。
10. 生成项目级 `AGENTS.md`、`task.md` 和 `spec/task.yaml`，并在 YAML 里显式包含 `clarifications_required` 和 `requirement_confirmation`。
11. 当初版完成后，生成一版预览测试结果；有 demo 数据就用 demo，没有就先生成 synthetic test data。
12. 用这版预览测试结果和开发者确认需求理解是否正确。
13. 后续工作交由更深层的 `projects/<project_slug>/AGENTS.md` 接管。

## 必须遵循的初始化流程

1. 先收集项目需求或问题陈述。
2. 基于这份需求陈述，再一步一步梳理项目目标、输入、输出、约束和成功标准。
3. 如果需求表述不清、不完整或互相冲突，必须先让开发者补充说明。
4. 在第一次对话时运行 `python checks/sync_skills.py .`，把 canonical skills 复制到 `.codex/skills/`、`.agent/skills/` 和 `.trae/skills/`。
5. 如果项目有输入数据，要求开发者把 demo 数据放到目标项目目录下，并在冻结协议前先检查。
6. 如果 demo 数据里有不清楚的字段名、字段含义、单位、编码或业务语义，必须继续追问开发者。
7. 在发明新 skill 或新流程之前，先使用 `skills/find-skills/SKILL.md`。
8. 如果没有合适的 skill，且缺失能力值得复用，再使用 `skills/skill-creator/SKILL.md` 创建项目级本地 skill。
9. 项目级 skill 放在 `projects/<project_slug>/skills/`。
10. 项目级输入、上下文和输出都放在项目目录内部。
11. 生成 `projects/<project_slug>/AGENTS.md`、`projects/<project_slug>/task.md` 和 `projects/<project_slug>/spec/task.yaml`。
12. `spec/task.yaml` 里的 `clarifications_required` 必须显式存在；在认定任务 ready 之前，这个列表必须为空。
13. 初版完成后，在 `output/preview/` 下生成一版预览测试结果；优先使用 demo 数据，没有 demo 时显式生成 synthetic test data。
14. 在把 bootstrap 结果视为正确之前，必须先让开发者确认这版预览测试结果是否符合预期需求。

## 约束

- 不要把这个仓库当作业务交付仓库。
- 不要用项目级规则覆盖根目录 bootstrap 文件。
- 根 `AGENTS.md` 永远是初始化引导器。
- 项目级规则必须写进 `projects/<project_slug>/AGENTS.md`。
- 优先复用已有 skills，而不是直接创建新的。
- 生成任务文件时，必须显式标注不确定项。
- 先从开发者的项目需求或问题陈述出发，不要一开始就把需求压成一组结构化字段。
- 结构化的目标、输入、输出、约束和成功标准，必须从需求陈述中一步一步推导出来。
- 不要把含糊需求当成可接受输入，必须先让开发者讲清楚。
- 如果存在 demo 数据，冻结任务协议前必须先读取并检查。
- 如果字段名、字段含义、单位或业务语义不清楚，必须先问清楚再继续。
- `task.md` 里的未决问题必须和 `spec/task.yaml` 里的 `clarifications_required` 保持同步。
- 不要省略 `clarifications_required`，也不要在它非空时把任务标记为 ready。
- 初版完成后不要跳过“预览测试结果 + 用户确认”这一步。
- 生成预览测试结果时，有 demo 用 demo，没有 demo 就明确生成 synthetic test data，并在 `requirement_confirmation` 中记录这个选择。
- `skills/` 是唯一 canonical 源目录。
- `.codex/skills/`、`.agent/skills/` 和 `.trae/skills/` 都是同步生成的镜像目录，不要直接编辑。
- 同步 skills 时，如果目标目录不存在就创建；如果目标里已经有同名 skill，就跳过。
- `AGENTS_CN.md` 和 `START_HERE_CN.md` 只是给开发者阅读的中文镜像；如果 `AGENTS.md` 或 `START_HERE.md` 更新，必须在同一次修改里同步更新对应中文文件。

## 校验

在认定这个初始化仓库可用之前，至少执行：

- `python checks/validate_bootstrap_repo.py validate .`
- `python checks/validate_task_contract.py validate projects/<project_slug>`
- 确认生成的 `spec/task.yaml` 使用 `clarifications_required: []` 后再交接。
- 确认任务协议里包含 `requirement_confirmation` 和预览结果路径。
- 确认开发者已经基于预览测试结果接受或修正了需求理解。
