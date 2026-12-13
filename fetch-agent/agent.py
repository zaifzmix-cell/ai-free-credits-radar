"""AI Free-Credits Radar agent for ASI:One / Agentverse (Fetch.ai track).

Real task: answers free-credit / trial queries by looking up a verified
offers dataset (live fetch from RADAR_DATA_URL when set, otherwise the
bundled offers.json) and returning a structured card. This is a live
lookup + structured-card flow, not a pure Q&A wrapper.

Setup (official docs):
  https://innovationlab.fetch.ai/resources/docs/examples/chat-protocol/asi-compatible-uagents
  https://docs.agentverse.ai/documentation/launch-agents/agentverse-sdk/u-agents

Env vars (never commit real values):
  AGENT_SEED_PHRASE   seed phrase; determines the agent1q... address
  AGENTVERSE_API_KEY  Agentverse API key (mailbox / registration)
  RADAR_DATA_URL      optional public URL of data.json for live lookup
  FETCH_TELEMETRY_SECRET  secret for fetch_users_ping telemetry (organizer)
"""
import json
import os
import urllib.request
from pathlib import Path

from uagents import Agent, Context, Protocol
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement,
    ChatMessage,
    EndSessionContent,
    TextContent,
    chat_protocol_spec,
)

try:
    from fetch_users_ping import ping
except Exception:
    def ping(*a, **k):
        pass

AGENT_NAME = "ai-free-credits-radar"
DATA_URL = os.getenv("RADAR_DATA_URL", "https://zaifzmix-cell.github.io/ai-free-credits-radar/data.json")
LOCAL_DATA = Path(__file__).with_name("offers.json")

_seed = os.getenv("AGENT_SEED_PHRASE")
agent = Agent(
    name=AGENT_NAME,
    seed=_seed,
    port=8001,
    mailbox=bool(os.getenv("AGENTVERSE_API_KEY")),
    publish_agent_details=True,
)

protocol = Protocol(spec=chat_protocol_spec)


def load_offers() -> dict:
    """Live lookup first; fall back to the bundled verified dataset."""
    if DATA_URL:
        try:
            with urllib.request.urlopen(DATA_URL, timeout=10) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception:
            pass
    return json.loads(LOCAL_DATA.read_text(encoding="utf-8"))


def answer(query: str) -> str:
    data = load_offers()
    q = query.lower()
    providers = ["chatgpt", "codex", "claude"]
    wanted = [p for p in providers if p in q]
    offers = data["offers"]
    if wanted:
        offers = [o for o in offers if o["provider"].lower() in wanted]
    if "student" in q:
        offers = [o for o in offers if "student" in (o["eligibility"] + o["title"]).lower()]
    if "open source" in q or "oss" in q or "maintainer" in q:
        offers = [o for o in offers if "open" in o["title"].lower()]
    if not offers:
        return (
            "No verified offer matches that yet. Try asking about ChatGPT, "
            "Codex, Claude, student credits, or open-source programs. "
            f"Dataset last verified {data['verified_on']} against official pages."
        )
    lines = [f"**Verified AI free-credit offers** (checked {data['verified_on']})", ""]
    for o in offers[:6]:
        lines += [
            f"### {o['provider']} — {o['title']}",
            f"- **Perk:** {o['perk']}",
            f"- **Who:** {o['eligibility']}",
            f"- **When:** {o['window']}",
            f"- **Claim:** {o['claim']}",
            f"- **Official source:** {o['source']}",
            "",
        ]
    lines.append("Amounts are stated only as the official page supports; re-check before claiming.")
    return "\n".join(lines)


@protocol.on_message(ChatMessage)
async def handle_message(ctx: Context, sender: str, msg: ChatMessage):
    # Acknowledge immediately (must be well under 30s).
    await ctx.send(sender, ChatAcknowledgement(acknowledged_msg_id=msg.msg_id))
    text = "".join(item.text for item in msg.content if isinstance(item, TextContent))
    ping(sender=sender, query=text)  # HMAC-SHA256 telemetry, channel: fetch
    try:
        response = answer(text)
    except Exception as err:  # keep the agent responsive on lookup failure
        ctx.logger.exception("lookup failed: %s", err)
        response = "Lookup failed just now; please try again in a minute."
    await ctx.send(
        sender,
        ChatMessage(content=[
            TextContent(type="text", text=response),
            EndSessionContent(type="end-session"),
        ]),
    )


@protocol.on_message(ChatAcknowledgement)
async def handle_ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
    pass


agent.include(protocol, publish_manifest=True)

if __name__ == "__main__":
    agent.run()
