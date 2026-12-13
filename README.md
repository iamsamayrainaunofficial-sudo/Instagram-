# Instagram Agent 🎬

**Hands-free Instagram clipping system** — saanchit-agents concept pe bana, ek hi work: Instagram Reels.

## Concept (same as Telegram earning bot)
```
GitHub Actions cron (*/30 + 7-10 PM window har 15 min, zero cost)
   -> Scout: naye paid campaigns discover karke Telegram pe batata hai
   -> Queue: campaign footage se 9:16 clip render (ffmpeg overlay captions)
   -> Publish: IG Graph API REELS post (host -> container -> publish -> permalink)
   -> Alert: Telegram pe reel link + campaign + 30-min submit reminder
   -> State: repo me commit (STATE.json + data/) — durability system
```

## Setup (one-time)
1. **Secrets** (Settings -> Secrets -> Actions):
   - `IG_ACCESS_TOKEN`, `IG_USER_ID` — @reelbazaar.clips
   - `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` — @clipalert_2026_bot
   - Optional: `GROQ_API_KEY` / `GEMINI_API_KEY` / `NVIDIA_API_KEY` (brain chain)
2. Actions tab se **Run workflow** ek baar test karo.
3. Bas. Roz 7-10 PM IST pe clip auto-post hogi.

## Aapka kaam
- Campaign join karo (1-click, Whop/Content Rewards pe)
- Telegram alert aaye to link Whop pe submit karo (30 min window)
- Payout account verify rakho

## Durability
- `AGENTS.md` = 12 binding rules | `CHECKPOINT.md` = diary | `STATE.json` = GPS | `RESTORE.md` = unimportable ledger
- Rules: no merge/rebase (user manual), secrets print mana, 1 clip/day warmup, campaign compliance verbatim
