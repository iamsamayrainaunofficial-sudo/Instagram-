import json
import urllib.parse
import urllib.request

from . import config


def send(text: str) -> bool:
    if not config.TELEGRAM_BOT_TOKEN or not config.TELEGRAM_CHAT_ID:
        return False
    try:
        url = (
            "https://api.telegram.org/bot" + config.TELEGRAM_BOT_TOKEN
            + "/sendMessage?" + urllib.parse.urlencode(
                {"chat_id": config.TELEGRAM_CHAT_ID, "text": text[:4000],
                 "parse_mode": "HTML", "disable_web_page_preview": "false"})
        )
        with urllib.request.urlopen(url, timeout=30) as resp:
            return json.loads(resp.read()).get("ok", False)
    except Exception:
        return False


def approve_card(title: str, details: str, proposal_id: str) -> str | None:
    """Yes/No approval card (concept from saanchit agents). Returns message id if sent."""
    text = f"<b>APPROVAL CHAHIYE</b>\n{title}\n\n{details}\n\nproposal_id: {proposal_id}"
    if not config.TELEGRAM_BOT_TOKEN or not config.TELEGRAM_CHAT_ID:
        return None
    try:
        url = (
            "https://api.telegram.org/bot" + config.TELEGRAM_BOT_TOKEN
            + "/sendMessage?" + urllib.parse.urlencode(
                {"chat_id": config.TELEGRAM_CHAT_ID, "text": text[:4000], "parse_mode": "HTML"})
        )
        with urllib.request.urlopen(url, timeout=30) as resp:
            out = json.loads(resp.read())
            return str(out.get("result", {}).get("message_id"))
    except Exception:
        return None
