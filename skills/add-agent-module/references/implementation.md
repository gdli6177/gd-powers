# 实现阶段清单

仅在用户明确通过 `docs/specs/agent-module/` 规格后执行。

## 实现原则

- 遵循目标项目代码风格与目录习惯
- 框架与 SDK 用法以 `design.md` 依赖选型为准
- 不引入与规格冲突的「顺便重构」
- 大任务完成后与用户确认再继续

## 推荐实现顺序

### 1. 目录骨架

创建 `design.md` 写明的 `…/agent/` 结构：

- `scenarios-skills/`
- `tools/`
- 其它（ui、confirm、router 等按设计）

### 2. LLM 代理

- 后端（或 BFF）对话接口
- 流式若已选型则一并落地
- **禁止**在此层调用业务 API
- **安全**：
  - **必做**：复用现有登录鉴权，未登录拒绝
  - **可选**（仅当 Phase 2 / `design.md` 已选防盗刷）：按用户（及可选 IP/租户）限流与配额；限制请求体大小、历史长度、并发；记录调用审计
  - 细节以 `design.md` 为准，并与目标项目现有网关/中间件对齐

### 3. 工具层

- 将 `tools-map.md` 中的项登记为 tool schema
- 执行器调用现有前端 API 封装
- 写工具走确认 UI（参数展示 → 确认 → 执行 → 回传结果）

### 4. Scenarios Skill

- 将 `scenarios-skills.md` 中高优先级场景落成运行时资产
- 生成并维护**场景目录**（id + 短摘要）
- 实现 `select_skill`：加载目标 Skill 全文、只挂其业务 tools；支持中途换绑
- 实现瘦 `general` 兜底（无匹配 / 非法 id）
- **不要**用纯关键词匹配当主路由

### 5. 对话 UI 与接入

- 按选型接入主应用导航/布局
- 串联：发消息 → 代理 → tool call → 前端执行/确认 → 继续对话

### 6. 充实与回归

- 按优先级继续补场景与工具
- 同步补自动化测试（见 `testing.md`）

### 7. 自动化测试（收工前门禁）

- 按 `references/testing.md` 编写并**实际执行**测试命令
- 默认 mock LLM；覆盖鉴权（及 design 中已选的防盗刷）、工具与写确认、`select_skill` 两级加载与 `general` 兜底
- 全部通过后，再对照 `requirements.md` 验收

## 自检清单

- [ ] 业务请求均走现有前端封装，且带登录态
- [ ] 模型 Key 不在前端
- [ ] LLM 代理接口：已登录鉴权；若 design 含防盗刷则已落限流/配额等
- [ ] 写操作有确认
- [ ] 未全量注入所有 Scenarios Skill / 业务 tools
- [ ] 路由为场景目录 + `select_skill`（非纯关键词主路由）；含 `general` 兜底
- [ ] 规格目录与运行时目录命名为 `scenarios-skills`
- [ ] 自动化测试已编写，且本地/约定命令执行通过
- [ ] `tasks.md` 状态已更新
