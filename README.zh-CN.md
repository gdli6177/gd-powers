# GD Powers

GD Powers 是 ligd（李宫殿）的个人 agent 技能合集，支持 Codex、Claude Code 和其他基于 skill 的 agent 运行时。

"powers" 指的是可复用的 agent 能力：帮助 agent 更精准地完成工作、减少重复 prompting 的实用构建块。

- skills：可复用的 `SKILL.md` 技能包
- subagents：maker / checker / reviewer 等角色定义
- MCP servers：集成说明和服务器模板
- loops：循环工程蓝图，用于重复性 agent 工作
- prompts：还没成为完整 skill 的耐用 prompt
- examples：展示如何组合使用的端到端示例

## 快速开始

安装单个技能：

```bash
npx skills add gdli6177/gd-powers@loop-engineering-generator
```

安装获客相关技能：

```bash
npx skills add gdli6177/gd-powers@spot-social-demand
npx skills add gdli6177/gd-powers@write-helpful-first-outreach
```

微信公众号文章排版：

```bash
npx skills add gdli6177/gd-powers@format-wechat-article
```

给 Web 项目嵌入 AI Agent 模块：

```bash
npx skills add gdli6177/gd-powers@add-agent-module
```

## 什么时候用什么

| 你想…… | 用这个技能 |
| --- | --- |
| 把 Markdown 转成微信编辑器可粘贴的精排 HTML | `format-wechat-article` |
| 分析 X/Reddit 帖子，判断是否隐藏真实需求 | `spot-social-demand` |
| 写"先帮忙、再提产品"的 Reddit 回复 / 评论 / DM / 邮件 | `write-helpful-first-outreach` |
| 把重复性任务设计成可验证的 agent 循环 | `loop-engineering-generator` |
| 给已有 Web 项目嵌入产品内 AI Agent 模块 | `add-agent-module` |

## 在 Codex 中使用

本仓库是一个 Codex 插件。插件清单在：

```text
.codex-plugin/plugin.json
```

技能目录在：

```text
skills/
```

本地开发时，将 Codex 指向本仓库作为本地插件。通过 GitHub 安装时，使用你的 Codex 环境支持的插件安装流程。

## 在 Claude Code 中使用

Claude Code 用户可以直接复制或软链接 `skills/` 下的技能文件夹：

```text
skills/
```

每个技能自包含，根目录有 `SKILL.md` 文件。

Subagent 模板在：

```text
subagents/templates/
```

## 通过 find-skills / npx skills 使用

本仓库采用标准的多技能布局：

```text
skills/<skill-name>/SKILL.md
```

用 `npx skills add gdli6177/gd-powers@<skill-name>` 安装指定技能。

## 包含的技能

### 内容发布

- `format-wechat-article`：将 Markdown 转为可直接粘贴到微信公众号编辑器的精排独立 HTML。

### 独立开发者获客

- `spot-social-demand`：分析 X 或 Reddit 帖子，还原任务、障碍、成本、现有做法和潜在需求。
- `write-helpful-first-outreach`：写"先帮忙、再推销"的 Reddit 回复、社区评论、私信或邮件，避免像发广告。

### Agent 工作流

- `loop-engineering-generator`：为重复性项目任务设计可验证的 agent 循环。
- `add-agent-module`：给已有 Web 项目嵌入产品内 AI Agent 模块--前端代执行业务 API 复用登录态，后端仅代理 LLM；先规格澄清与人工 review，再落地实现。

## 建议的获客工作流

这些技能可以组合使用：

```text
spot-social-demand
  -> write-helpful-first-outreach
  -> loop-engineering-generator
```

前两个用于识别需求和触达早期用户。
当工作流变得足够重复时，用 `loop-engineering-generator` 安全地自动化。

## 仓库约定

本仓库应保持可安装、可阅读。优先小而完整的能力，而非大而模糊的集合。新增贡献通常包含以下之一：

- `skills/<name>/SKILL.md` 下的完整技能
- `subagents/` 下的角色定义
- `mcp-servers/` 下的 MCP 服务器示例或集成说明
- `loops/` 下的循环蓝图
- 组合现有能力的示例

## 状态

v0.1.0 - 首次公开发布。由 ligd 维护的五个技能，覆盖获客、内容发布和 agent 工作流场景。