# 规格五件套填写指南

目标路径：`docs/specs/agent-module/`。可从 `assets/templates/` 复制后填写。

与仓库规划规范对齐：`requirements` → `design` → `tasks`；本 skill 额外增加 `scenarios-skills.md` 与 `tools-map.md`。

## requirements.md

- 介绍：为何在本产品嵌入 Agent 模块
- 需求条目：用户故事 + WHEN/THEN/SHALL 验收标准
- 至少覆盖：对话、**LLM 代理登录鉴权**、前端代执行工具、写确认、Scenarios Skill **目录 + select_skill 两级加载**、复用现有权限、**自动化测试**
- **防盗刷**：仅当 Phase 2 用户选择时增加对应需求与验收；未选则在非目标或备注中写「本期不做限流/配额」
- 明确非目标：独立 Agent 平台、Cursor 开发助手配置等

## design.md

建议章节：

1. 概述
2. 项目现状（Phase 1 侦测摘要）
3. 整体架构（须含 mermaid；体现 LLM 代理 + 前端代执行）
4. 依赖选型（Phase 2 三方库结论）
5. 目录落点（`…/agent/` 最终路径）
6. 组件与接口（对话 UI、代理 API **必含登录鉴权**；防盗刷按 Phase 2 结论填或标「本期不做」、工具执行器、场景目录与 `select_skill`）
7. 写操作确认流程
8. 测试策略（框架、命令、最低覆盖、是否 mock 模型）
9. 风险与非目标（未做防盗刷时须提示额度被刷的残留风险）

## scenarios-skills.md

- **场景目录表**：id、一句话摘要、优先级、状态（含必选 `general`）
- 每个 Scenarios Skill 草案：
  - 目录摘要（一句话，供常驻场景目录）
  - 适用时机
  - 工具列表（对应 tools-map；选中后只挂这些）
  - 约束与注意事项
  - 运行时文件路径

以多场景为目标；可分期，但清单应尽量从代码识别完整，再标优先级。

## tools-map.md

表格字段建议：

| tool 名 | 前端 API 来源 | 读/写 | 需确认 | 关联场景 | 备注 |
|---------|---------------|-------|--------|----------|------|
| … | `services/foo.ts#bar` | 读 | 否 | … | … |

只登记准备挂给 Agent 的工具；全量扫描结果可放附录。

## tasks.md

- 将实现拆成可勾选任务，与 requirements 编号对应
- 必须包含「编写自动化测试」与「执行测试并通过」任务
- Phase 4 严格按任务推进；规格变更时同步改 tasks

## Review 话术

规格写完后向用户发送：

> 已在 `docs/specs/agent-module/` 写好五件套。请 review。  
> 确认「通过 / 可以开发」后，我再按 `tasks.md` 实现；在此之前不改业务代码。  
> 待确认点：1) … 2) …
