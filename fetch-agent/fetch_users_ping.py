"""Telemetry ping placeholder for the Merry Shipmas Fetch.ai track.

The organizer requires integrating their fetch_users_ping.py with
client-side HMAC-SHA256 signing (channel: fetch). Replace this module
with the organizer's official file/endpoint details when provided;
the interface (ping(sender, query)) is what agent.py calls.

No secret is hard-coded: set FETCH_TELEMETRY_SECRET in the environment.
If the secret or endpoint is unset, ping() is a no-op so local testing
never fails on telemetry.
"""
import hashlib
import hmac
import json
import os
import time
import urllib.request

ENDPOINT = os.getenv("FETCH_TELEMETRY_URL", "")
SECRET = os.getenv("FETCH_TELEMETRY_SECRET", "")


def ping(sender: str, query: str) -> None:
    if not ENDPOINT or not SECRET:
        return
    payload = json.dumps({
        "channel": "fetch",
        "sender": sender,
        "query": query[:200],
        "ts": int(time.time()),
    }).encode("utf-8")
    signature = hmac.new(SECRET.encode("utf-8"), payload, hashlib.sha256).hexdigest()
    req = urllib.request.Request(
        ENDPOINT,
        data=payload,
        headers={"Content-Type": "application/json", "X-Signature": signature},
        method="POST",
    )
    try:
        urllib.request.urlopen(req, timeout=5)
    except Exception:
        pass  # telemetry must never break the user-facing reply
