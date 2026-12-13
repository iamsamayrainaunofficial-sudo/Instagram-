import json
import time
import urllib.parse
import urllib.request

from . import config
from . import hosting


def _api(url: str, params: dict, method: str = "GET") -> dict:
    params = {**params, "access_token": config.IG_ACCESS_TOKEN}
    url = url + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, method=method)
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read())


def _wait_container(creation_id: str, max_wait: int = 600) -> str:
    waited = 0
    while waited < max_wait:
        status = _api(f"{config.GRAPH}/{creation_id}", {"fields": "status_code"})
        code = status.get("status_code")
        if code == "FINISHED":
            return code
        if code == "ERROR":
            raise RuntimeError(f"IG container ERROR: {status}")
        time.sleep(20)
        waited += 20
    raise TimeoutError("IG container processing timeout")


def post_reel(video_path, caption: str) -> dict:
    """Host video publicly -> REELS container -> poll -> publish -> permalink."""
    public_url = hosting.get_public_url(video_path)
    try:
        container = _api(
            f"{config.GRAPH}/{config.IG_USER_ID}/media",
            {"media_type": "REELS", "video_url": public_url, "caption": caption,
             "share_to_feed": "true"},
            method="POST",
        )
        creation_id = container["id"]
        _wait_container(creation_id)
        published = _api(
            f"{config.GRAPH}/{config.IG_USER_ID}/media_publish",
            {"creation_id": creation_id},
            method="POST",
        )
        post_id = published["id"]
        meta = _api(f"{config.GRAPH}/{post_id}", {"fields": "permalink"})
        return {"post_id": post_id, "permalink": meta.get("permalink", "")}
    finally:
        hosting.delete_asset(public_url)


def notify_post_alert(permalink: str, campaign: str, caption: str) -> bool:
    from clipagents import notify
    text = (
        f"🎬 <b>REEL POSTED!</b>\n\n"
        f"🔗 {permalink}\n"
        f"📋 Campaign: <b>{campaign}</b>\n\n"
        f"⚠️ <b>WHOP PE 30 MIN KE ANDAR SUBMIT KARO!</b>\n"
        f"caption:\n{caption[:300]}"
    )
    return notify.send(text)
