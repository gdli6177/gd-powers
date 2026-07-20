# Agent 模块需求文档

## 介绍

[为何在本产品嵌入 Agent 模块；复用现有鉴权与前端 API 的目标]

## 非目标

- 独立 Agent 平台 / 服务账号代用户调业务接口
- Cursor / Claude 等编码助手配置
- [其它明确不做的事项]

## 需求

### 需求 1：产品内对话

**用户故事：** 作为[角色]，我希望在业务系统内与 Agent 对话，以便[价值]。

#### 验收标准

1. WHEN 用户打开 Agent 入口 THEN 系统 SHALL 展示对话界面
2. WHEN 用户发送消息 THEN 系统 SHALL 经由后端 LLM 代理返回回复（支持或不支持流式：按 design 选型）
3. WHEN …

### 需求 1a：LLM 代理登录鉴权

**用户故事：** 作为系统运营方，我希望 LLM 代理接口仅已登录用户可调，以便密钥与能力不被匿名滥用。

#### 验收标准

1. WHEN 未登录用户调用 LLM 代理接口 THEN 系统 SHALL 拒绝请求
2. WHEN 合法已登录用户调用 THEN 系统 SHALL 正常代理模型请求（模型侧按 design）
3. WHEN …

### 需求 1b：LLM 代理防盗刷（可选 — 仅 Phase 2 选择「鉴权 + 防盗刷」时保留）

**用户故事：** 作为系统运营方，我希望 LLM 代理接口受限流/配额保护，以便避免额度被耗尽。

> Phase 2 选「仅登录鉴权」时：删除本需求，并在「非目标」中注明「本期不做限流/配额等防盗刷」。

#### 验收标准

1. WHEN 已登录用户超过设计的频率/配额限制 THEN 系统 SHALL 拒绝或降级并返回明确错误
2. WHEN 合法已登录用户在限额内调用 THEN 系统 SHALL 正常代理模型请求
3. WHEN …

### 需求 2：前端代执行工具与权限复用

**用户故事：** 作为已登录用户，我希望 Agent 只能做我权限内的事，以便安全复用现有权限。

#### 验收标准

1. WHEN Agent 调用业务工具 THEN 系统 SHALL 由前端携带当前登录态执行现有 API
2. WHEN 用户无某接口权限 THEN 系统 SHALL 表现与直接调用该前端 API 一致的失败行为
3. WHEN …

### 需求 3：写操作确认

**用户故事：** 作为用户，我希望修改类操作需我确认，以便避免误操作。

#### 验收标准

1. WHEN Agent 发起写类工具调用 THEN 系统 SHALL 先展示接口与参数并等待确认
2. WHEN 用户拒绝 THEN 系统 SHALL 不执行该调用并告知 Agent
3. WHEN …

### 需求 4：Scenarios Skill 两级加载

**用户故事：** 作为用户，我希望 Agent 能覆盖尽量多的业务场景且准确进入对应能力，以便少出现「问了却调不到场景/工具」。

#### 验收标准

1. WHEN 用户意图匹配某场景 THEN 系统 SHALL 经由 `select_skill` 加载对应 Scenarios Skill 及其工具子集
2. WHEN 场景较多 THEN 系统 SHALL NOT 将全部 Scenarios Skill 正文与全部业务 tools 一次性注入上下文
3. WHEN 无合适场景或 skill_id 非法 THEN 系统 SHALL 进入 `general` 兜底并引导澄清或再选
4. WHEN 用户中途切换话题且模型再次 `select_skill` THEN 系统 SHALL 卸载旧 Skill 业务 tools 并挂载新 Skill 的 tools
5. WHEN …

### 需求 5：自动化测试

**用户故事：** 作为开发与维护者，我希望 Agent 模块具备可一键执行的自动化测试，以便回归时发现鉴权、工具与场景加载问题。

#### 验收标准

1. WHEN 执行 `design.md` 约定的测试命令 THEN 系统 SHALL 全部通过
2. WHEN 运行默认自动化测试 THEN 用例 SHALL 使用 mock 模型，不依赖真实付费 LLM 调用
3. WHEN 未登录场景有对应用例 THEN 测试 SHALL 覆盖拒绝行为
4. WHEN Phase 2 已选防盗刷 THEN 测试 SHALL 覆盖超限流/配额的拒绝或错误码
5. WHEN …
