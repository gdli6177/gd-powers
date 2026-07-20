# 架构硬约束与目录约定

本文件固化 grilling 结论。执行 `add-agent-module` 时默认遵守；用户要求偏离时须显式确认。

## 调用链

```text
用户 ↔ 对话 UI（前端）
         │
         ├─ 业务工具调用：前端代执行（带浏览器登录态）→ 现有业务 API
         │                    ↑ 写操作先展示参数，用户确认后再执行
         │
         └─ 对话/工具结果 → 后端 Agent 接口（仅 LLM 代理）→ 模型
                              ↑ 密钥在服务端；接口须登录鉴权；防盗刷（限流/配额等）按 Phase 2 可选
```

### 前端代执行

- 模型只产出 tool call（名称 + 参数）
- 前端用现有请求封装执行
- 权限 = 当前登录用户在前端能调的接口
- 禁止：服务端用用户 token / 服务账号代调业务 API（除非用户书面改架构）

### LLM 代理

- 后端（或 BFF）提供 Agent 对话接口
- 只负责模型请求、流式响应、编排
- 禁止：浏览器持有模型 API Key 直连

#### 代理接口安全

LLM 代理是高成本入口，不可匿名「转发模型」：

1. **登录鉴权（硬性必做）**：复用目标项目现有用户登录态；未登录一律拒绝。禁止匿名、禁止仅靠「知道 URL」即可调用
2. **权限控制（建议）**：按项目需要限制可调用角色/功能开关（与现有权限体系对齐）；必要时单独能力点（如「可使用 Agent」）
3. **防盗刷（Phase 2 可选，默认不做）**：若用户选择，再落限流与配额（按用户及可选 IP/租户）、请求约束（正文长度、历史轮次、并发）、审计（调用者、时间、用量）。未选则规格中标明「本期不做」，风险节可提示额度被刷的残留风险

鉴权结论写入 `design.md`「LLM 代理接口」；`requirements.md` 须有鉴权验收标准。防盗刷相关条目仅在用户选择后写入。

### 前端 API 工具化

- 从现有 `services/` / `api/` / hooks 登记 tool schema + 执行函数
- 不平行再造一套业务 HTTP 客户端

### 写操作确认

- 读：可自动执行
- 写（创建/修改/删除等）：先确认再执行

### Scenarios Skill 与两级加载

- 从代码与接口使用方式识别尽量多的业务场景，各生成一份 Scenarios Skill
- **禁止**把全部 Skill 正文与全部业务 tools 一次性注入上下文
- **禁止**把纯关键词/正则匹配当作主路由（易触发不到或误触发）

#### 运行时约定（目录点名）

```text
常驻：场景目录（id + 一句话摘要）+ 元工具 select_skill / …
    → 主对话模型调用 select_skill(skill_id)
    → 注入该 Skill 全文，且只挂该 Skill 绑定的业务 tools
    → 允许会话中再次 select_skill 换绑
无合适场景 / 非法 id → 加载瘦 general 兜底 Skill（澄清与再选，不开业务写工具）
```

目录条目必须短、可区分；详细用法写在各 Skill 正文，不写进常驻目录。

## 目录约定

### 规格（目标项目）

```text
docs/specs/agent-module/
├── requirements.md
├── design.md
├── scenarios-skills.md
├── tools-map.md
└── tasks.md
```

### 运行时（目标项目，路径随 monorepo 微调）

```text
…/agent/                    # 如 src/agent 或 apps/web/src/agent
├── scenarios-skills/       # Scenarios Skill 资产
├── tools/                  # 工具注册与前端执行器
└── …                       # UI、确认流、select_skill 编排等
```

模块名约定为 `agent`；前缀路径按目标项目结构选择，并在 `design.md` 写明最终路径。

## 相关 ADR（本仓库）

若在 `gd-prompt-note` 内工作，可参考：

- `docs/adr/0001-frontend-tool-execution-llm-proxy.md`
- `docs/adr/0002-scenarios-skills-on-demand.md`
