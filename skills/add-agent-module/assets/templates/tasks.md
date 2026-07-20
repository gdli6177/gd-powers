# Agent 模块任务列表

> 仅在 requirements / design / scenarios-skills / tools-map review 通过后执行。  
> 勾选表示完成。

## 任务

- [ ] 1.0 创建 `…/agent/` 目录骨架（scenarios-skills、tools 等）
- [ ] 2.0 实现后端 LLM 代理接口（不含业务 API 调用）
- [ ] 2.1 LLM 代理登录鉴权（复用登录态；未登录拒绝）
- [ ] 2.2 LLM 代理防盗刷：限流/配额、请求约束、审计（仅 Phase 2 已选时保留本任务）
- [ ] 3.0 实现工具注册与前端执行器
- [ ] 3.1 写操作确认流程
- [ ] 4.0 落地场景目录、`select_skill`、P0 Scenarios Skill 与 `general` 兜底
- [ ] 4.1 支持会话中再次 select_skill 换绑 tools
- [ ] 5.0 对话 UI 与主应用入口接入
- [ ] 6.0 按 tools-map / scenarios-skills 充实 P1 场景
- [ ] 7.0 编写自动化测试（代理鉴权；若已选防盗刷则含限流/配额；工具与写确认、select_skill/general；LLM mock）
- [ ] 7.1 执行项目测试命令并全部通过（记录命令与结果）
- [ ] 8.0 对照 requirements.md 验收（须在 7.1 通过之后）

## 需求追踪

| 需求 | 相关任务 |
|------|----------|
| 需求 1 对话 | 2.0, 5.0 |
| 需求 1a 登录鉴权 | 2.1, 7.0 |
| 需求 1b 防盗刷（可选） | 2.2, 7.0 |
| 需求 2 前端代执行 | 3.0, 7.0 |
| 需求 3 写确认 | 3.1, 7.0 |
| 需求 4 Scenarios Skill 两级加载 | 4.0, 4.1, 6.0, 7.0 |
| 需求 5 自动化测试 | 7.0, 7.1 |
