# AI Free-Credits Radar Agent (Fetch.ai track)

ASI:One-compatible uAgent that answers free-credit/trial queries with a
live lookup over a verified offers dataset and returns a structured card.

Example prompt (1 line, for the submission):
`What verified free credits or trials can a solo builder claim for Claude or Codex right now?`

## Run locally
```bash
python -m venv.venv && source.venv/bin/activate # Windows:.venv\Scripts\activate
pip install -r requirements.txt
cp.env.example.env # fill AGENT_SEED_PHRASE etc., never commit.env
python agent.py # note the agent1q... address in the startup log
```

## 上架步骤清单 (Agentverse → ASI:One)
Official docs:
- https://innovationlab.fetch.ai/resources/docs/examples/chat-protocol/asi-compatible-uagents
- https://docs.agentverse.ai/documentation/launch-agents/agentverse-sdk/u-agents
- https://docs.agentverse.ai/documentation/getting-started/enable-chat-protocol

1. [] 注册 Agentverse 账号 (agentverse.ai)，与 ASI:One 账户邮箱一致 (zaifzmix@gmail.com)。
2. [] 生成并妥善保存 seed phrase，写入 `.env` 的 `AGENT_SEED_PHRASE`（决定 agent1q... 地址，勿提交到 git）。
3. [] 在 Agentverse 创建 API key，写入 `AGENTVERSE_API_KEY`。
4. [] 本地运行 `python agent.py`，确认日志出现 agent1q... 地址、Manifest published: AgentChatProtocol。
5. [] 打开日志里的 Agent Inspector 链接 → Connect → Mailbox，完成 mailbox 连接（日志出现 "Successfully registered as mailbox agent in Agentverse"）。
6. [] 在 Agentverse dashboard 编辑 Agent Profile：name `AI Free-Credits Radar`，handle 尽早注册（如 `@ai-free-credits-radar`；索引需 8-24 小时，截止 2026-12-20 15:59 北京时间，务必提前）。
7. [] 用 Chat with Agent 在 ASI:One 里实测上面的 example prompt，确认结构化卡片返回且 ack < 30 秒。
8. [] 拿到 direct ASI:One link `https://asi1.ai/ai/<handle>` 与 Agentverse profile URL（验证 agent1q... 地址）。
9. [] 接入主办方官方 `fetch_users_ping.py`（HMAC-SHA256, channel: fetch），替换本目录占位实现，填 `FETCH_TELEMETRY_URL/SECRET`。
10. [] 若网站已公开部署，把 `RADAR_DATA_URL` 指向公开 data.json，实现 live lookup；否则用内置 offers.json。
11. [] Feedback 2/2/1：给 2 个项目评价、收到 2 个评价、记录 1 处基于反馈的改动。
12. [] 提交前给用户看，确认后再在 Merry Shipmas app 提交（agent 地址、ASI:One link、example prompt、GitHub repo URL）。

注意：agent 必须保持运行才能被 ASI:One 调用；比赛期间需常驻运行（本地电脑或部署到云端，需用户确认部署方式）。
