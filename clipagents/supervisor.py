import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import config
from . import ingest
from . import instagram
from . import render

QUEUE_DIR = Path("queue")
OUT_DIR = Path("out")


def _ist_hour() -> int:
    now = datetime.now(timezone(timedelta(minutes=config.IST)))
    return now.hour


def parse_line(line: str) -> dict | None:
    parts = [p.strip() for p in line.split("::")]
    if len(parts) < 2 or not parts[0].startswith("http"):
        return None
    url, caption = parts[0], parts[1]
    segs = parts[2].split("|") if len(parts) > 2 and parts[2] else []
    segments = []
    for seg in segs:
        try:
            rng, text = seg.split(":", 1)
            start, end = [float(x) for x in rng.split("-")]
            segments.append({"start": start, "end": end, "overlay": text.strip()})
        except ValueError:
            continue
    return {"url": url, "caption": caption, "segments": segments}


def process_queue() -> list[dict]:
    """Process queue/*.txt within IST 19-21 window. Idempotent: file moves to done/ or failed/."""
    if _ist_hour() not in (19, 20, 21):
        return []
    done, failed = QUEUE_DIR / "done", QUEUE_DIR / "failed"
    for d in (done, failed, OUT_DIR):
        d.mkdir(parents=True, exist_ok=True)
    results = []
    for txt in sorted(QUEUE_DIR.glob("*.txt")):
        campaign = txt.stem
        lines = [l for l in txt.read_text(encoding="utf-8").splitlines()
                 if l.strip() and not l.strip().startswith("#")]
        posted = False
        error = ""
        for line in lines:
            job = parse_line(line)
            if not job:
                continue
            try:
                src = ingest.ingest(job["url"], OUT_DIR / "footage")
                segs = job["segments"] or [{"start": 0, "end": 15, "overlay": "watch till the end"}]
                seg = segs[0]
                clip = render.render_clip(
                    src.path, seg["start"], seg["end"], seg["overlay"],
                    OUT_DIR / "to_post" / f"{campaign}-{src.slug}.mp4",
                )
                if config.AUTO_POST and config.IG_ACCESS_TOKEN:
                    meta = instagram.post_reel(clip, job["caption"])
                    instagram.notify_post_alert(meta["permalink"], campaign, job["caption"])
                    results.append({"campaign": campaign, "status": "posted",
                                    "permalink": meta["permalink"]})
                else:
                    results.append({"campaign": campaign, "status": "rendered",
                                    "path": str(clip)})
                posted = True
                break  # 1 clip/day per queue file
            except Exception as exc:  # noqa: BLE001
                error = f"{type(exc).__name__}: {str(exc)[:200]}"
        target = done if posted else failed
        (target / txt.name).write_text(txt.read_text(encoding="utf-8"), encoding="utf-8")
        txt.unlink()
        if not posted:
            results.append({"campaign": campaign, "status": "failed", "error": error})
    return results
