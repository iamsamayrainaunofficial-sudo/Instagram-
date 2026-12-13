import json
import mimetypes
import urllib.request
from pathlib import Path

from . import config


def _api(url: str, method: str = "GET", data: bytes | None = None, headers: dict | None = None) -> dict:
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read())


def get_public_url(video_path: Path, tag: str = "clip-hosting") -> str:
    """Upload video as release asset -> browser_download_url (public URL for IG container)."""
    repo = config.GITHUB_REPOSITORY
    headers = {"Authorization": f"token {config.GITHUB_TOKEN}", "Accept": "application/vnd.github+json"}
    releases = _api(f"https://api.github.com/repos/{repo}/releases/tags/{tag}", headers=headers)
    release_id = releases["id"]
    upload_url = releases["upload_url"].split("{")[0]
    name = video_path.name
    mime = mimetypes.guess_type(name)[0] or "application/octet-stream"
    data = video_path.read_bytes()
    out = _api(
        f"{upload_url}?name={name}", method="POST", data=data,
        headers={**headers, "Content-Type": mime},
    )
    return out["browser_download_url"]


def delete_asset(asset_url: str) -> None:
    """Delete a release asset by its download URL (cleanup after IG publish)."""
    try:
        repo = config.GITHUB_REPOSITORY
        headers = {"Authorization": f"token {config.GITHUB_TOKEN}", "Accept": "application/vnd.github+json"}
        name = asset_url.rsplit("/", 1)[-1]
        releases = _api(f"https://api.github.com/repos/{repo}/releases/tags/clip-hosting", headers=headers)
        assets = _api(f"https://api.github.com/repos/{repo}/releases/{releases['id']}/assets", headers=headers)
        for asset in assets:
            if asset["name"] == name:
                req = urllib.request.Request(
                    f"https://api.github.com/repos/{repo}/releases/assets/{asset['id']}",
                    method="DELETE", headers=headers)
                urllib.request.urlopen(req, timeout=60)
                return
    except Exception:
        pass
