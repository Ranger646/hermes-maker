# 任务执行初始化仓库

用一套可复用的 agent-first 范式，把不断到来的新需求快速转换成业务项目仓库骨架。

这个仓库存在的原因是：你会持续拿到很多类型不同的新需求项目，而每次建仓、定规则、定协议、定 skills、定启动流程，往往都在重复劳动。  
这个仓库的职责，就是把一个新需求标准化地转换成 `projects/<project_slug>/` 下可运行的项目起步结构。

## 这是什么

- 这是一个 bootstrap 仓库，不是业务交付仓库
- 这是一个把“新需求”转换成“项目工作区”的统一范式
- 这是根级 harness，用来引导开发者和 agent 一起完成项目初始化

## 你会得到什么

- 根级 bootstrap 规则：`AGENTS.md`
- 首次会话说明：`START_HERE.md`
- canonical 本地技能目录：`skills/`
- 同步到 `.codex/skills/`、`.agent/skills/`、`.trae/skills/` 的镜像能力
- 用于生成项目级文件的模板
- 轻量级校验和同步脚本

## 行为来源

- agent 的行为以 `AGENTS.md` 和 `START_HERE.md` 为准
- `AGENTS_CN.md` 和 `START_HERE_CN.md` 只是给开发者阅读的中文镜像
- 真正进入项目执行阶段后，应由 `projects/<project_slug>/AGENTS.md` 接管

## 仓库结构

```text
.
+-- AGENTS.md
+-- START_HERE.md
+-- AGENTS_CN.md
+-- START_HERE_CN.md
+-- README.md
+-- README_CN.md
+-- checks/
+-- projects/
+-- skills/
+-- templates/
+-- .codex/skills/   # 生成镜像
+-- .agent/skills/   # 生成镜像
`-- .trae/skills/    # 生成镜像
```

关键目录说明：

- `skills/`：本地 skills 的唯一 canonical 源目录
- `templates/`：项目级 `AGENTS.md`、`task.md`、`spec/task.yaml` 的模板
- `projects/`：真实项目目录生成位置
- `checks/`：校验和同步脚本

## 快速开始

在仓库根目录开启会话，第一句可以直接说：

```text
Read AGENTS.md and START_HERE.md, then help me bootstrap a new project in projects/<project_slug>/.
```

## Bootstrap 工作流

推荐流程如下：

1. 先把 canonical skills 同步到隐藏的 agent 技能目录
2. 先收集需求陈述或问题陈述
3. 再一步一步推导目标、输入、输出、约束和成功标准
4. 如果需求仍然含糊，就继续追问澄清
5. 如果有 demo 数据，先读取并检查
6. 在发明新 skill 之前先用 `find-skills`
7. 只有在缺失能力确实值得复用时才用 `skill-creator`
8. 生成：
   - `projects/<project_slug>/AGENTS.md`
   - `projects/<project_slug>/task.md`
   - `projects/<project_slug>/spec/task.yaml`
9. 用 `clarifications_required` 显式记录未决问题
10. 用 demo 数据或 synthetic test data 生成 preview 结果
11. 用 preview 结果和开发者确认需求理解是否正确
12. 只有未决问题清空后，才把项目视为 ready

## 校验命令

```powershell
python checks/sync_skills.py .
python checks/validate_bootstrap_repo.py validate .
python checks/validate_task_contract.py validate projects/<project_slug>
```

## Bootstrap 完成后如何使用

项目目录创建完成后，进入项目使用阶段。

推荐做法：

1. 切换到 `projects/<project_slug>/`
2. 在该目录下开启新的会话
3. 第一条提示使用：

```text
Read AGENTS.md, task.md, and spec/task.yaml, then work only inside this project directory.
```

这是最稳的路径，因为 bootstrap 完成后，应由项目级 `AGENTS.md` 接管后续规则。

如果仍停留在仓库根目录，也可以继续使用，但必须明确告诉 agent：只在 `projects/<project_slug>/` 内工作，并先读取该项目下的 `AGENTS.md`、`task.md` 和 `spec/task.yaml`。

## 当前范围

- 面向任务执行系统类项目
- 强制使用 `task.md + task.yaml` 双文件协议
- 要求用 `clarifications_required` 显式管理未决问题
- 要求在任务 ready 前生成 preview 结果并完成开发者确认
- 支持从 bootstrap repo 继续演进到更完整的 harness-maker 体系

## 说明

- `skills/` 是唯一 canonical 技能源
- `.codex/skills/`、`.agent/skills/`、`.trae/skills/` 都是生成出来的镜像目录
- 根目录规则只负责 bootstrap；后续应切换到项目级规则
