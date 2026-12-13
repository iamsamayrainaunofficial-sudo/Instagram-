import shutil
import time
from dataclasses import dataclass
from pathlib import Path

import yt_dlp


@dataclass
class Source:
    path: Path
    title: str
    slug: str


def _slugify(text: str) -> str:
    keep = [c if c.isalnum() else "-" for c in text.lower()]
    slug = "".join(keep).strip("-")
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug[:60] or "video"


def ingest(source: str, workdir: Path) -> Source:
    """Download source video (Drive/YouTube/direct URL). 429 => retry with backoff (3 tries)."""
    workdir.mkdir(parents=True, exist_ok=True)
    candidate = Path(source)
    if candidate.exists():
        return Source(path=candidate.resolve(), title=candidate.stem, slug=_slugify(candidate.stem))

    opts = {
        "outtmpl": str(workdir / "%(id)s.%(ext)s"),
        "format": "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b",
        "merge_output_format": "mp4",
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "js_runtimes": {"node": {}},
        "remote_components": ["ejs:github"],
        "extractor_args": {"youtube": {"player_client": ["tv", "web", "android_vr"]}},
    }
    info = None
    ydl = None
    for attempt in range(3):
        try:
            with yt_dlp.YoutubeDL(opts) as dl:
                ydl = dl
                info = dl.extract_info(source, download=True)
            break
        except yt_dlp.utils.DownloadError as exc:
            if ("429" not in str(exc) and "Too Many Requests" not in str(exc)) or attempt == 2:
                raise
            time.sleep(90 * (attempt + 1))
    path = Path(ydl.prepare_filename(info)).with_suffix(".mp4")
    title = info.get("title") or path.stem
    return Source(path=path, title=title, slug=_slugify(title))


def require_ffmpeg() -> None:
    if shutil.which("ffmpeg") is None:
        raise RuntimeError("ffmpeg not found")
