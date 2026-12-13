import json
import re
import time
import urllib.request
from pathlib import Path

from . import notify

DISCOVER_URL = "https://contentrewards.com/c/discover"
SEEN_PATH = Path("data/.scout-seen.json")


def _fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8", "ignore")


def _walk(node, depth: int = 0) -> list[dict]:
    out = []
    if depth > 6:
        return out
    if isinstance(node, dict):
        text = json.dumps(node, ensure_ascii=False)
        if "reward" in text.lower() or "prize" in text.lower():
            out.append(node)
        for value in node.values():
            out.extend(_walk(value, depth + 1))
    elif isinstance(node, list):
        for item in node:
            out.extend(_walk(item, depth + 1))
    return out


def scout_once(min_reward_usd: float = 500.0) -> list[dict]:
    try:
        html = _fetch(DISCOVER_URL)
    except Exception:
        return []
    leads = {}
    for blob in re.findall(r"\{.*?\}(?=<)", html)[:400]:
        try:
            for node in _walk(json.loads(blob)):
                text = json.dumps(node, ensure_ascii=False)[:500]
                key = str(node.get("id") or node.get("slug") or hash(text) % 10**8)
                if key not in leads:
                    leads[key] = {"raw": text}
        except Exception:
            continue
    seen = set()
    if SEEN_PATH.exists():
        seen = set(json.loads(SEEN_PATH.read_text())["seen"])
    fresh = [l for k, l in leads.items() if k not in seen]
    if fresh:
        lines = "\n".join(f"- {l['raw'][:180]}" for l in fresh[:5])
        notify.send(f"🔎 <b>SCOUT: naye campaigns mile!</b>\n{lines}\n\nJoin karke batao — baki sab agent karega.")
    SEEN_PATH.parent.mkdir(parents=True, exist_ok=True)
    SEEN_PATH.write_text(json.dumps({"seen": sorted(set(seen) | set(leads))[-300:]}))
    return fresh
