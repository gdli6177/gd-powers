---
name: add-agent-module
description: |
  Use when the user wants to add an in-product AI Agent module to an existing Web project, embed conversational AI that reuses the project's APIs and auth, scaffold agent capabilities into a business app, or generate docs/specs/agent-module before implementing. Also use when they mention 给项目加 Agent、嵌入 Agent 模块、产品内 Agent、前端代执行工具、Scenarios Skill、或按现有权限接大模型对话。
  Do NOT use for Cursor/Claude coding-agent setup, standalone Agent platforms, or pure prompt-writing with no product module.
---

# Add Agent Module

为**已有 Web 业务项目**嵌入产品内 **Agent 模块**：用户在业务系统里对话使用 AI；业务 API 由前端代执行以复用登录态与权限；后端只代理 LLM。

**核心原则：** 先规格澄清与人工 review，再写代码。重心是流程与思路，不绑定单一前端框架。

## 硬约束（不可在问答中推翻）

执行本 skill 时默认采用下列架构（详见 `references/architecture.md`）：

1. **前端代执行**业务 API（浏览器登录态）；不另建权限体系
2. **后端仅 LLM 代理**（密钥留服务端）；不代调业务 API；**代理接口必须登录鉴权**（复用登录态，禁止匿名可调）。**防盗刷**（限流/配额等）非硬约束，由 Phase 2 让用户选择；默认推荐仅鉴权
3. **前端 API 工具化**（复用现有 services/api/hooks）
4. **写操作必须人工确认**
5. **多场景** → 生成 **Scenarios Skill**；运行时用**场景目录 + `select_skill` 两级加载**（不靠纯关键词主路由）
6. 规格固定落在 `docs/specs/agent-module/`；运行时落在 `…/agent/`（含 `scenarios-skills/`、`tools/`）

若用户明确要求改上述任一条，先停下来确认是否偏离本 skill；确认后再改，并记入 `design.md`。

## 工作流总览

```text
Phase 0  确认目标项目与工作目录
    ↓
Phase 1  侦测项目（栈、依赖、前端 API 层、鉴权方式、测试体系）
    ↓
Phase 2  问答澄清（场景范围、三方库选型等）—— 一次一问，带推荐项
    ↓
Phase 3  写出规格五件套 → 请用户 review
    ↓
Phase 4  review 通过后，按 tasks.md 实现（一次一步或按任务确认）
    ↓
Phase 5  自动化测试通过 → 再对照 requirements.md 验收
```

**门禁：**
- Phase 3 未经用户明确同意（如「通过」「可以开发」），禁止进入 Phase 4 改业务代码。
- Phase 4 功能开发完成后，**必须先跑通自动化测试**，再进入/宣布验收完成；禁止「只手测、无自动化」直接收工。

## Phase 0 — 确认目标

1. 确认目标项目根目录（用户可能在别的仓库打开会话，或指定目标项目路径）
2. 若存在该项目的 `CONTEXT.md` / `docs/adr/`，先读再继续
3. 向用户确认：本次是「只出规格」还是「规格通过后继续实现」

## Phase 1 — 侦测项目

探索目标仓库，产出简短侦测摘要（写进后续 `design.md` 的「项目现状」）：

| 侦测项 | 查找线索 |
|--------|----------|
| 前端框架 | package.json、目录结构（React/Vue/Angular/其它） |
| 已有 UI / 组件库 | antd、mui、element、自研组件库等 |
| 请求封装 | `services/`、`api/`、`request`、axios/fetch 封装 |
| 鉴权方式 | cookie / token / header；前端如何带登录态 |
| 后端形态 | BFF、Java、Node 等同仓或分仓 |
| 已有 AI 相关依赖 | `ai`、openai SDK、langchain 等 |
| 测试体系 | 测试框架、脚本（`test`/`vitest`/`jest`/`pytest` 等）、现有用例目录与 CI |

侦测用工具完成，**不要把能查到的事实再问用户**。

读 `references/architecture.md` 核对硬约束与目录约定。

## Phase 2 — 问答澄清

一次只问一个问题；每个问题给出 **推荐项** 与简短理由。可问可跳过的典型主题：

1. 首批要覆盖的业务场景优先级（仍以多场景为目标，可分期）
2. **三方库选型**（必做）— 读 `references/library-selection.md`
3. **LLM 代理防盗刷范围**（必做）— 登录鉴权为硬性必做；是否另做限流/配额/请求约束/审计由用户选。**推荐：仅登录鉴权**（先上线、成本低；额度风险可后续补）。备选：鉴权 + 限流/配额（及可选请求约束、审计）
4. 对话 UI 形态（抽屉 / 独立页 / 嵌入现有壳）——可与 UI 库问题合并或分拆
5. 会话是否落库
6. 其它用户主动提出的约束

将答案累积，供 Phase 3 写文档。不要在本阶段写业务实现代码。

## Phase 3 — 写出规格五件套

在**目标项目**创建：

```text
docs/specs/agent-module/
├── requirements.md
├── design.md
├── scenarios-skills.md
├── tools-map.md
└── tasks.md
```

模板与填写说明见 `references/spec-guide.md`，可复制 `assets/templates/` 后填空。

写完后明确请用户 review，并列出待确认点。等待用户通过后再继续。

## Phase 4 — 实现

仅在用户确认规格后执行。读 `references/implementation.md`。

建议顺序：

1. 落地 `…/agent/` 目录骨架（`scenarios-skills/`、`tools/` 等）
2. 后端 LLM 代理接口（不调业务 API；含登录鉴权；防盗刷仅当 Phase 2 已选则做）
3. 前端工具注册与执行器（读自动 / 写确认）
4. Scenarios Skill：场景目录 + `select_skill` 两级加载（含 `general` 兜底、允许中途换场景）
5. 对话 UI 与主应用接入
6. 按场景迭代充实 tools 与 skills
7. **编写并跑通自动化测试**（见 `references/testing.md`；与功能实现同迭代，勿全部堆到最后）

实现时遵循目标项目已有代码风格；框架细节以 Phase 2 选型为准，本 skill 不规定死某一 SDK 的写法。

每完成一个 `tasks.md` 中的大项，向用户同步进度并确认是否继续。

## Phase 5 — 自动化测试与验收

**先测试，再宣布完成。** 读 `references/testing.md`。

1. 优先复用目标项目已有测试框架与命令；没有则在 `design.md` 约定最小可运行方案并落地
2. 至少覆盖：LLM 代理鉴权（及 Phase 2 已选的防盗刷）、工具读自动与写确认、`select_skill` 两级加载与 `general` 兜底（可用 mock 模型，勿依赖真实付费调用做默认 CI）
3. **实际执行**项目测试命令，确认通过；把命令与结果摘要记入对话或 `tasks.md`
4. 再对照 `requirements.md` 逐条验收；缺项补实现、补测试或回写文档

未跑自动化测试或测试失败时，不得声称 Agent 模块已交付完成。

## 术语

与本仓库 `CONTEXT.md` 及目标项目规格文档保持一致：

- **Agent 模块** — 产品内功能，非独立 Agent 平台、非 Cursor 开发助手
- **Scenarios Skill** — 运行时场景能力单元（目录 `scenarios-skills/`）
- **元 Skill** — 即本 skill（`add-agent-module`）

## 常见错误

| 错误 | 纠正 |
|------|------|
| 未 review 就改业务代码 | 停在 Phase 3，等「通过」 |
| 后端用服务账号调业务 API | 改回前端代执行 |
| 浏览器直连模型带 Key | 改回后端 LLM 代理 |
| LLM 代理接口匿名可调 | 复用登录鉴权，未登录拒绝，写入 design 与验收 |
| 用户选了防盗刷却未实现限流/配额 | 按 Phase 2 结论补限流/配额等，写入 design 与验收 |
| 全量注入所有 Scenarios Skill | 改为目录 + select_skill 两级加载 |
| 用纯关键词做主路由选 Skill/tools | 改为场景目录点名；关键词仅可作目录编写辅助 |
| 另起一套 HTTP 客户端调业务接口 | 复用前端已有 API 封装 |
| 目录叫 `skills/` 或 `scenarios/` | 使用 `scenarios-skills/` |
| 把换框架当成选型 | 选型只谈 Agent 相关三方库 |
| 功能写完只手测、无自动化 | 补测试并执行通过后再验收 |

## 参考文件

| 文件 | 何时读 |
|------|--------|
| `references/architecture.md` | Phase 1 起；任何架构疑问时 |
| `references/library-selection.md` | Phase 2 三方库问答 |
| `references/spec-guide.md` | Phase 3 写规格 |
| `references/implementation.md` | Phase 4 实现前 |
| `references/testing.md` | Phase 4 写测 / Phase 5 跑测前 |
| `assets/templates/*` | 创建规格文件时复制 |
