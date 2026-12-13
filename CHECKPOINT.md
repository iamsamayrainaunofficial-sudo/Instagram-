# CHECKPOINT.md — Instagram Agent diary

## EXP-001 — Repo migration + rebuild (2026-12-13)
- **Kya**: Purana account crazyfourmovies-blip GitHub se 404 (suspended/removed). Poora ClipAgents repo + local clone lost. Naya account iamsamayrainaunofficial-sudo, naya repo Instagram-.
- **Recovery attempt**: GitHub API 404 (user + repo), local workspace wiped, koi backup nahi mila. CONCEPT recover hua: architkansra/Telegram repo (saanchit agents) ka architecture as base.
- **Rebuild**: Instagram-only agent, same concept: cron grid -> scout -> queue -> render -> IG post -> Telegram alert -> state commit. Core modules: config, llm (NVIDIA->Gemini->Groq fail-closed chain), notify, ingest (429 retry), render (9:16 drawtext), hosting (Releases), instagram (Graph API REELS), supervisor (IST 19-21 gate + done/failed idempotent), scout, main.
- **Carried learnings**: 429 retry-with-backoff, 16-cron window grid, self-consuming markers, no-merge rule (user manual merges only), secrets user hi dalta hai.
- **Pending**: secrets user se (IG_ACCESS_TOKEN, IG_USER_ID, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID + optional LLM keys). TROLLHEIM clip queue me ready hai (126-138s). TROLLHEIM font (TikTok Classic 2) render me pending. Emiru/Mumford/First Press clips baad me.
- **Seekh**: durability system kaam aaya — concept + rules chat-summary se recover hue, code se nahi. Isliye CHECKPOINT itna detailed rakhte hain.
