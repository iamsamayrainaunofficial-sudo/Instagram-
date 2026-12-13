import json
import subprocess
import sys
from pathlib import Path

from . import config
from . import notify
from . import scout
from . import supervisor

STATE_PATH = Path("STATE.json")


def load_state() -> dict:
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    return {"last_exp": "EXP-000", "next_action": "", "last_commit": ""}


def save_state(state: dict) -> None:
    STATE_PATH.write_text(json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8")


def commit_state(state: dict) -> None:
    """Commit state + diary artifacts (no rebase, no merge — plain commit/push)."""
    save_state(state)
    subprocess.run(["git", "config", "user.name", "clipagents-bot"], check=False)
    subprocess.run(["git", "config", "user.email", "actions@users.noreply.github.com"], check=False)
    subprocess.run(["git", "add", "STATE.json", "data/", "out/"], check=False)
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode
    if diff != 0:
        subprocess.run(["git", "commit", "-m", "chore: state update [skip ci]"], check=False)
        subprocess.run(["git", "push"], check=False)


def run_cycle() -> int:
    state = load_state()
    print("[ig-agent] cycle start")
    try:
        scout.scout_once()
    except Exception as exc:  # noqa: BLE001
        print(f"[ig-agent] scout error: {exc}")
    try:
        results = supervisor.process_queue()
        for r in results:
            print(f"[ig-agent] {r['campaign']}: {r['status']}")
    except Exception as exc:  # noqa: BLE001
        print(f"[ig-agent] queue error: {exc}")
        notify.send(f"⚠️ Queue error: {str(exc)[:200]}")
    state["last_commit"] = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    commit_state(state)
    print("[ig-agent] cycle complete")
    return 0


if __name__ == "__main__":
    sys.exit(run_cycle())
