# 技能（Skills）

本目录下的每个文件夹都应是一个独立的技能：

```text
skills/<skill-name>/SKILL.md
```

一个好的技能包含：

- 清晰的 YAML frontmatter，至少包含 `name` 和 `description`
- 简洁的工作流说明
- 可选的 `references/`、`scripts/` 或 `assets/`，仅在有助于复用时才提供
- 不包含私有路径、密钥或仅适用于特定项目的假设

当前可用的技能：

- `add-agent-module`：为已有 Web 业务项目嵌入产品内 AI Agent 模块——前端代执行业务 API 复用登录态，后端仅代理 LLM；先规格澄清与人工 review，再落地实现。
- `find-painful-customers`：识别有强烈痛点的客户群体、购买信号，以及在哪里能找到首批用户。
- `format-wechat-article`：将 Markdown 转换为可直接粘贴到微信公众号编辑器的精排独立 HTML。
- `loop-engineering-generator`：为重复性项目任务设计可验证的 agent 循环（loop）。
- `rank-cold-start-opportunities`：对 Reddit 帖子、社区、用户抱怨和潜在线索进行排序，找出今天最值得参与的目标。
- `spot-social-demand`：分析用户提供的 X 或 Reddit 帖子，识别任务、阻碍、成本、现有做法和潜在需求。
- `write-helpful-first-outreach`：撰写"先帮忙、再推销"的 Reddit 回复、社区评论、私信或邮件，避免显得像在发广告。
