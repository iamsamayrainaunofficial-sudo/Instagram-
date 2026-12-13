import subprocess
from pathlib import Path


def render_clip(src: Path, start: float, end: float, overlay: str, out: Path) -> Path:
    """9:16 1080x1920 clip with top overlay text (POV style). No whisper needed (overlay mode)."""
    out.parent.mkdir(parents=True, exist_ok=True)
    dur = max(3.0, min(60.0, end - start))
    safe = (overlay.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\u2019")
            .replace("%", "\\%"))
    vf = (
        "scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920,"
        f"drawtext=text='{safe}':fontcolor=white:fontsize=64:box=1:boxcolor=black@0.55:"
        "boxborderw=24:x=(w-text_w)/2:y=180"
    )
    cmd = [
        "ffmpeg", "-y", "-ss", str(start), "-t", str(dur), "-i", str(src),
        "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
    if proc.returncode != 0:
        raise RuntimeError(f"render failed: {proc.stderr[-400:]}")
    return out
