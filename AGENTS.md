# Instagram Agent — AGENTS.md (binding rulebook)

Ye rules har session ke liye binding hain. Naya session pehle ye file padhe.

## Rule 1 — Root-cause first
Kuch fail ho to patch nahi, root cause chain nikalo (A -> B -> C). Fix CLASS, not instance.

## Rule 2 — Mid-round backup
Round ke beech bhi commit karo, 4 trigger points pe: fix verified, data staged, milestone decision, session end (WIP bhi). `[mid-round]` prefix use karo.

## Rule 3 — Zero-loss sweep
Naya data aaye to: repo me copy? commit? /tmp inventory? scripts committed? Jo import nahi ho sakta wo RESTORE.md ledger me KYA/KYUN/RECOVERY ke saath.

## Rule 4 — Secrets
Secret values kabhi repo/chat me print nahi karna. Agent secrets nahi daal sakta — user manually dalta hai (GitHub integration 403).

## Rule 5 — Geography
India user: YouTube posting OFF (restricted), TikTok OFF (banned). Instagram ONLY. US/CA-audience campaigns pe warn karo (Indian followers = low rate).

## Rule 6 — Resume protocol
Naya session: STATE.json -> CHECKPOINT.md -> data/ staged files. Chat se resume NAHI, repo se.

## Rule 7 — Hinglish
User Hinglish me baat karta hai. Simple, seedha, honest.

## Rule 8 — Permission-first
Bina bataye repo structure change / naya campaign join / payout actions nahi.

## Rule 9 — Posting window (hard rule)
Queue files sirf IST hours 19-21 (7-10 PM) process hoti hain. Cron grid `*/15 13-16` + `17,47 * * * *`. Double-post impossible: file process hone pe done/ me chali jati hai.

## Rule 10 — Merge/prohibited operations
`git pull --rebase`, `git merge`, force-push — agent IN sab NAHI karega. Sirf plain commit + push. Merge user manually karega.

## Rule 11 — One clip/day warmup
Week 1: max 1 clip/day. Week 2: 2/day. Week 3+: 3-4/day. Naya campaign tabhi jab pehla clip approved ho.

## Rule 12 — Campaign compliance
data/campaign-rules.json rules verbatim follow karo (exact caption, tags, watermark, no-comment rules). Compliance break = rejection = paisa zero.
