# Buffer posting (since 2026-12-10)

Bill, 2026-12-10: Metricool's free plan hit its 20-posts/month limit (each network counts), so Late Checkout, Paint Counter
and White Elephant failed on all 4 networks. "Use Buffer for this." Posting now goes through the Buffer connector;
Metricool stays connected only for analytics (read-only).

- Buffer account legojacobs7@gmail.com, organization "My organization" id 6b1ae10cd2b5337b412c44a8, timezone America/Chicago.
- Free plan: 3 channels, 10 scheduled posts per channel at a time (refills as posts publish). Plan for Instagram, TikTok,
  YouTube; Facebook is dropped unless Bill upgrades or says otherwise (weakest platform, see LEARNINGS lesson 6).
- Channels: none linked yet as of 12-10 11:30 CT (Bill was having trouble linking Instagram; trying the web version).
  Always call list_channels first; never guess channel ids.

## Rotation rule (Bill, 2026-12-10: "from now on we will rotate between buffer and metricool so we don't run out of space")
- Metricool free = 20 published posts per calendar month, each network counts (one episode on 4 networks = 4). Resets on the 1st.
  It is used up for December 2026 (Late Checkout, Paint Counter, White Elephant, Bingo Night, Hibachi, Assembly all errored "account limit").
- Buffer free = 10 queued posts per channel at a time, no monthly cap — it carries the regular schedule.
- Each production run: count Metricool posts already published this month (getScheduledPosts from the 1st, status PUBLISHED, per network).
  Alternate episodes between the two (Metricool, Buffer, Metricool, ...) while Metricool has room for all the networks the episode needs;
  once Metricool would go over 20 for the month, use Buffer only. Never schedule an episode on both tools for the same network.
- Log which tool each episode went through in EPISODES.md.

## Backlog (videos uploaded to Buffer, not yet live anywhere) — post in this order into the next free 10:00 / 18:00 CT slots

| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 34 | Late Checkout | 6b1ae128b3a1e8aecd57db5c | failed on Metricool 12-09; waiting for Buffer channels |
| 35 | The Paint Counter | 6b1ae12a97173b6ecb8a67c6 | failed on Metricool 12-09; waiting |
| 36 | White Elephant | 6b1ae12cfbe1550b191051c3 | failed on Metricool 12-10; waiting |
| 37 | Bingo Night | 6b1ae12622be469f314dd502 | Metricool 12-10 18:00 will fail (limit); waiting |
| 38 | The Hibachi | 6b1ae12e84a72240461ff91b | Metricool 12-11 10:00 will fail; waiting |
| 39 | Some Assembly Required | 6b1ae13097173b6ecb8a67cd | Metricool 12-11 18:00 will fail; waiting |

Captions/titles: reuse the ones in the Metricool posts (EPISODES.md has the episodes; caption text is in the Metricool planner).

## create_post settings per channel (one create_post call per channel, mode customScheduled, schedulingType automatic)
- Instagram: assets [{video:{id}}], metadata.instagram {type "reel", shouldShareToFeed true, isAiGenerated true}
- TikTok: metadata.tiktok {title "<short hook + emoji>", isAiGenerated true}
- YouTube: metadata.youtube {type "short" (only if ≤ 3 min, vertical), title "<Hook In Title Case> #shorts", categoryId "23" (Comedy), privacy "public", madeForKids false, isAiGenerated true}
- Facebook (only if linked): metadata.facebook {type "reel"}
- text = the clean caption (hook + share prompt + hashtags), no swears.
