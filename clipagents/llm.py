import json
import urllib.request

from . import config


def _post_json(url: str, payload: dict, headers: dict | None = None, timeout: int = 60) -> dict:
    data = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read())


def _chat_completions(base: str, key: str, model: str, system: str, prompt: str, extra: dict | None = None) -> str | None:
    try:
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.4,
            "max_tokens": 700,
        }
        if extra:
            payload.update(extra)
        out = _post_json(
            base.rstrip("/") + "/chat/completions",
            payload,
            headers={"Authorization": f"Bearer {key}"},
        )
        return (out.get("choices") or [{}])[0].get("message", {}).get("content")
    except Exception:
        return None


def _gemini(system: str, prompt: str) -> str | None:
    if not config.GEMINI_API_KEY:
        return None
    try:
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            "gemini-2.0-flash:generateContent?key=" + config.GEMINI_API_KEY
        )
        payload = {
            "system_instruction": {"parts": [{"text": system}]},
            "contents": [{"parts": [{"text": prompt}]}],
        }
        out = _post_json(url, payload)
        return out["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        return None


def brain(system: str, prompt: str) -> str | None:
    """Brain chain: NVIDIA NIM -> Gemini -> Groq. Fail-closed (None => caller uses heuristic)."""
    if config.NVIDIA_API_KEY:
        out = _chat_completions(
            "https://integrate.api.nvidia.com/v1",
            config.NVIDIA_API_KEY,
            "nvidia/llama-3.3-nemotron-super-49b-v1",
            system,
            prompt,
        )
        if out:
            return out
    out = _gemini(system, prompt)
    if out:
        return out
    if config.GROQ_API_KEY:
        out = _chat_completions(
            "https://api.groq.com/openai/v1",
            config.GROQ_API_KEY,
            "llama-3.3-70b-versatile",
            system,
            prompt,
        )
        if out:
            return out
    return None
