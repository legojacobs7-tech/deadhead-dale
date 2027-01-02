# Buffer posting (since 2026-12-10)

Bill, 2026-12-10: Metricool's free plan hit its 20-posts/month limit (each network counts), so Late Checkout, Paint Counter
and White Elephant failed on all 4 networks. "Use Buffer for this." Posting now goes through the Buffer connector;
Metricool stays connected only for analytics (read-only).

- Buffer account legojacobs7@gmail.com, organization "My organization" id 6b1ae10cd2b5337b412c44a8, timezone America/Chicago.
- Free plan: 3 channels, 10 scheduled posts per channel at a time (refills as posts publish). Plan for Instagram, TikTok,
  YouTube; Facebook is dropped unless Bill upgrades or says otherwise (weakest platform, see LEARNINGS lesson 6).
- Channels linked (12-10 11:37 CT): TikTok deadhead_dale 6b1ae3445ead0a865d85293d, YouTube Deadhead_dale 6b1ae32b5ead0a865d852839.
  Instagram not linked yet (Bill trying the web version at home); Facebook not planned on free. Always call list_channels first; never guess channel ids.

## Rotation rule (Bill, 2026-12-10: "from now on we will rotate between buffer and metricool so we don't run out of space")
- Metricool free = 20 published posts per calendar month, each network counts (one episode on 4 networks = 4). Resets on the 1st.
  It is used up for December 2026 (Late Checkout, Paint Counter, White Elephant, Bingo Night, Hibachi, Assembly all errored "account limit").
- Buffer free = 10 queued posts per channel at a time, no monthly cap — it carries the regular schedule.
- Each production run: count Metricool posts already published this month (getScheduledPosts from the 1st, status PUBLISHED, per network).
  Alternate episodes between the two (Metricool, Buffer, Metricool, ...) while Metricool has room for all the networks the episode needs;
  once Metricool would go over 20 for the month, use Buffer only. Never schedule an episode on both tools for the same network.
- Log which tool each episode went through in EPISODES.md.

## Backlog — scheduled 12-10 (videos uploaded to Buffer, not yet live anywhere) — post in this order into the next free 10:00 / 18:00 CT slots

| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 34 | Late Checkout | 6b1ae128b3a1e8aecd57db5c | **scheduled on Buffer 12-10 18:00 CT (TikTok + YouTube)**; Instagram still missing |
| 35 | The Paint Counter | 6b1ae12a97173b6ecb8a67c6 | **scheduled on Buffer 12-11 10:00 CT (TikTok + YouTube)**; Instagram still missing |
| 36 | White Elephant | 6b1ae12cfbe1550b191051c3 | **scheduled on Buffer 12-11 18:00 CT (TikTok + YouTube)**; Instagram still missing |
| 37 | Bingo Night | 6b1ae12622be469f314dd502 | **scheduled on Buffer 12-12 10:00 CT (TikTok + YouTube)**; Instagram still missing |
| 38 | The Hibachi | 6b1ae12e84a72240461ff91b | **scheduled on Buffer 12-12 18:00 CT (TikTok + YouTube)**; Instagram still missing |
| 39 | Some Assembly Required | 6b1ae13097173b6ecb8a67cd | **scheduled on Buffer 12-13 10:00 CT (TikTok + YouTube)**; Instagram still missing |

Captions/titles: reuse the ones in the Metricool posts (EPISODES.md has the episodes; caption text is in the Metricool planner).

## create_post settings per channel (one create_post call per channel, mode customScheduled, schedulingType automatic)
- Instagram: assets [{video:{id}}], metadata.instagram {type "reel", shouldShareToFeed true, isAiGenerated true}
- TikTok: metadata.tiktok {title "<short hook + emoji>", isAiGenerated true}
- YouTube: metadata.youtube {type "short" (only if ≤ 3 min, vertical), title "<Hook In Title Case> #shorts", categoryId "23" (Comedy), privacy "public", madeForKids false, isAiGenerated true}
- Facebook (only if linked): metadata.facebook {type "reel"}
- text = the clean caption (hook + share prompt + hashtags), no swears.

Next free slot after the backlog: 2026-12-13 18:00 CT.

## Scheduled 2026-12-11 (production run)
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 40 | The Mall Santa | 6b1bd7e8f9442cfea93c0498 | scheduled on Buffer 12-13 18:00 CT (TikTok + YouTube); Instagram not linked |
| 41 | The Christmas Card | 6b1bf0185f14333734b06c44 | scheduled on Buffer 12-14 10:00 CT (TikTok + YouTube); Instagram not linked |

Next free slot: 2026-12-14 18:00 CT. Buffer queue: 7 scheduled posts per channel (free plan max 10). If Instagram gets linked, add the backlog episodes to Instagram at the same times when still in the future.

## Scheduled 2026-12-12 (production run)
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 42 | The Ladder | 6b1d1d6d0ecf221fa3046eeb | scheduled on Buffer 12-14 18:00 CT (TikTok + YouTube); Instagram not linked |
| 43 | The Rental Counter | 6b1d334f9ac329252be42be6 | scheduled on Buffer 12-15 10:00 CT (TikTok + YouTube); Instagram not linked |

Next free slot: 2026-12-15 18:00 CT. Buffer queue: 7 scheduled posts per channel (free plan max 10).

## Scheduled 2026-12-13 (production run)
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 44 | Make a Copy | 6b1e79e18181bcd746186dcc | scheduled on Buffer 12-15 18:00 CT (TikTok + YouTube); Instagram not linked |
| 45 | Level Four | 6b1e855427e599f27e67b92e | scheduled on Buffer 12-16 10:00 CT (TikTok + YouTube); Instagram not linked |

Next free slot: 2026-12-16 18:00 CT. Buffer queue: 7 scheduled posts per channel (free plan max 10). Metricool December limit still used up (Buffer only until 2027-01-01).

## FAILED — needs re-posting (stats run 2026-12-13)
| Ep | Title | Buffer video asset id | Channel | Status |
|----|-------|-----------------------|---------|--------|
| 38 | The Hibachi | 6b1ae12e84a72240461ff91b | YouTube only (TikTok went out fine 12-12 18:03) | **ERROR** on YouTube 12-12 18:00 CT: "The daily posting limit for this channel has been reached!" Buffer post id 6b1ae37f893872aee38d0b62. |

YouTube via Buffer looks capped at ~2 uploads per day / 24 h: Paint Counter (12-11 10:03) + White Elephant (12-12 00:02 UTC) + Bingo (12-12 10:03) went out, and Hibachi at 18:00 CT (00:00 UTC) failed while White Elephant was still inside the 24 h window.
Stats run 2026-12-14: Hibachi YT still not re-posted. **Some Assembly Required (12-13 10:03 YT, Buffer post sent) shows 0 views at ~8 h — UNCONFIRMED on YouTube**; if it is still at 0 tomorrow, treat it as failed and re-post it on YouTube too. The Ladder YT (12-14 18:00) is inside 24 h of Mall Santa's YT upload (12-13 18:02) — at risk.
Re-post Hibachi on YouTube only in a slot that keeps YouTube at ≤2 uploads in any 24 h (e.g. replace or push back an 18:00 YT copy), and when scheduling 18:00 YT posts, keep each one > 24 h after the previous 18:00 YT post (e.g. 18:05 rather than 18:00) so the cap isn't hit again. This is Bill's call if it means dropping a slot — ask him.

## Scheduled 2026-12-14 (production run)
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 46 | Eight Seconds | 6b1fc469017cec580f927f38 | scheduled on Buffer 12-16 18:00 CT TikTok, 18:05 CT YouTube (YouTube 24 h cap rule); Instagram not linked |
| 47 | No Receipt | 6b1fd8f30c164ba554e2b8ee | scheduled on Buffer 12-17 10:00 CT TikTok, 10:05 CT YouTube; Instagram not linked |

Also 12-14: Make a Copy's YouTube copy moved 18:00 → 18:05 CT (12-15) per the YouTube 24 h rule. Moving The Ladder's YouTube copy (12-14 18:00 → 18:05) was blocked by the run's permission check — still at 18:00, right at 24 h after Mall Santa's YT upload, so it may hit the cap.
Next free slot: 2026-12-17 18:00 CT. Buffer queue: 7 scheduled posts per channel (free plan max 10).

## Scheduled 2026-12-15 (production run)
**NEW YouTube limit:** Buffer refused a second YouTube post on 12-17 at scheduling time: "You have already scheduled the maximum number of posts YouTube allows in a day (1)."
So from now on only ONE YouTube copy per calendar day can be scheduled through Buffer. The two-a-day YouTube copies already queued for 12-15 and 12-16 were accepted earlier but may fail when they go out (The Ladder, 12-14 18:02, went out fine).
Which episode gets the daily YouTube spot is Bill's call.

| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 48 | Rocky Road | 6b21187a4d06ff07e3002d4c | scheduled on Buffer 12-17 18:00 CT TikTok only; **YouTube copy NOT scheduled** (daily limit, No Receipt has 12-17); Instagram not linked |
| 49 | Trivia Night | 6b212e01e2b1b883dfe0614b | scheduled on Buffer 12-18 10:00 CT TikTok, 10:10 CT YouTube; Instagram not linked |

Next free slot: 2026-12-18 18:00 CT (YouTube already used on 12-18 by Trivia Night). Buffer queue at 06:10 CT: TikTok 7, YouTube 6 scheduled (free plan max 10).
YouTube backlog (never posted there): Hibachi (ep 38), Rocky Road (ep 48). ElevenLabs credits: ~23.5k left until the reset around 12-23 (about 2.2k per two-episode run).

Stats run 2026-12-15: Hibachi YT still not posted. **Some Assembly Required IS live on YouTube (7 views, 1 like at ~35 h — stuck, not failed): don't re-post it without Bill's OK** (it would be a duplicate). The Ladder's YT copy went out fine 12-14 18:02 (404 views in 3 h), so two YT posts went out on 12-14. Make a Copy YT (12-15 18:05) and Eight Seconds YT (12-16 18:05) are second copies of the day — check them after they're due.

## Scheduled 2026-12-16 (production run)
**Failed since the last run:** The Rental Counter (ep 43) on YouTube, 12-15 10:00 CT: "daily posting limit for this channel has been reached" (Buffer post 6b1d335b6424bceeb2133248, asset 6b1d334f9ac329252be42be6). TikTok copy not affected. Not re-posted.

| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 50 | You Are Here | 6b226091620d2f9d17bf4f27 | scheduled on Buffer 12-18 18:00 CT TikTok only; **YouTube copy NOT scheduled** (daily limit, Trivia Night has 12-18); Instagram not linked |
| 51 | Pre-Trip | 6b2269a15e93792054b92c3d | scheduled on Buffer 12-19 10:00 CT TikTok, 10:15 CT YouTube; Instagram not linked |

Next free slot: 2026-12-19 18:00 CT (YouTube already used on 12-19 by Pre-Trip). Buffer queue at 04:37 CT: TikTok 7, YouTube 5 scheduled (free plan max 10).
YouTube backlog (never posted there): Hibachi (ep 38), Rental Counter (ep 43), Rocky Road (ep 48), You Are Here (ep 50). At risk: Eight Seconds YouTube (12-16 18:05, second copy that day). ElevenLabs credits: ~21k left until the reset around 12-23.

Stats run 2026-12-16: Rental Counter YT confirmed FAILED, Hibachi YT still not posted. Best guess from the send times of all 11 Buffer Shorts: **a cap of 2 YouTube posts in any rolling 24 h, counted from the actual send time** (a 10:00 post can go out as late as 10:06):
- Failed: Hibachi (due 12-12 18:00; White Elephant 12-11 18:02:06 + Bingo still in the window) and Rental Counter (due 12-15 10:00; Christmas Card 12-14 10:05:40 + The Ladder still in the window).
- Tight but went out: White Elephant and The Ladder, each sent 1-2 min after an older post left the window. Make a Copy (12-15 18:05:09) had room.
**Eight Seconds YT (12-16 18:05:00) could go either way**: Make a Copy went out 12-15 18:05:09 and Level Four goes out at 10:00 today. 18:15 CT or later should clear it; the stats run did not move it (it doesn't change the schedule), Bill was told. Keep 10+ min of margin whenever a YouTube post would be the third in 24 h.

## Scheduled 2026-12-17 (production run)
**Failed since the last run:** Level Four (ep 45, 12-16 10:00 CT) and Eight Seconds (ep 46, 12-16 18:05 CT) on YouTube, both "daily posting limit for this channel has been reached". TikTok copies not affected. Not re-posted.
Make a Copy (sent 12-15 18:05:09) was the only YouTube post in the 24 h before each of them, so the cap now looks like **1 YouTube post per rolling 24 h** (not 2). Keep each day's YouTube copy 24 h + a few minutes after the last one: No Receipt 12-17 10:05, Trivia Night 12-18 10:10, Pre-Trip 12-19 10:15, next 12-20 10:20.

| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 52 | Ice Fishing | 6b23b01a92c8cc357523d15a | scheduled on Buffer 12-19 18:00 CT TikTok only; **YouTube copy NOT scheduled** (daily limit, Pre-Trip has 12-19); Instagram not linked |
| 53 | The Conveyor Belt | 6b23b98fa400ff854d373ad3 | scheduled on Buffer 12-20 10:00 CT TikTok, 10:20 CT YouTube; Instagram not linked |

Next free slot: 2026-12-20 18:00 CT (YouTube already used on 12-20 by The Conveyor Belt). Buffer queue at 04:30 CT: TikTok 7, YouTube 4 scheduled (free plan max 10).
YouTube backlog (never posted there): Hibachi (ep 38), Rental Counter (ep 43), Level Four (ep 45), Eight Seconds (ep 46), Rocky Road (ep 48), You Are Here (ep 50), Ice Fishing (ep 52). ElevenLabs credits: ~18.7k left until the reset around 12-23.

Stats run 2026-12-17: Level Four and Eight Seconds YT confirmed FAILED; Hibachi and Rental Counter YT still not posted. Agree with **1 YouTube post per rolling 24 h, counted from the actual send time**.
**Trivia Night YT (12-18 10:10) is too tight:** No Receipt is due 12-17 10:05, but the 10:00 Shorts have gone out 3-6 min after their due time, so it can land less than 24 h before 10:10. Same 5-min margin on 12-19 (10:15) and 12-20 (10:20). Use a gap of at least 24 h 30 min from the previous actual send time (e.g. 10:40, then 11:15, 11:50), or alternate 10 AM and 6 PM with a skipped slot. The stats run did not move anything.
Make a Copy YT is live but stuck (50 views at ~32 h), like Some Assembly Required (7): don't re-post either without Bill's OK.

## Scheduled 2026-12-18 (production run)
**YouTube times moved this run** (LEARNINGS rule: each Short >= 24 h 30 min after the previous one's actual send): No Receipt actually went out 12-17 10:11, so Trivia Night 10:10 -> **10:45** (12-18), Pre-Trip 10:15 -> **11:20** (12-19), Conveyor Belt 10:20 -> **11:55** (12-20). TikTok copies unchanged.

| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 54 | The Doorbell Camera | 6b24ff84f9fb0f20176168b4 | scheduled on Buffer 12-20 18:00 CT TikTok only (post 6b24ff8c5eede3945fe7c2a0); **YouTube copy NOT scheduled** (Conveyor Belt has 12-20); Instagram not linked |
| 55 | The Old Year Won't Leave | 6b25050ffa13c1dc45fe68ec | scheduled on Buffer 12-21 10:00 CT TikTok (post 6b250518528dc8e768447320), **12:30 CT YouTube** (post 6b250518d38ef6b539309fda, 24 h 35 min after Conveyor Belt's 11:55); Instagram not linked |

Next free slot: 2026-12-21 18:00 CT (YouTube already used on 12-21 by The Old Year Won't Leave; next YouTube no earlier than 12-22 13:05 CT). Buffer queue at ~04:05 CT: TikTok 7, YouTube 4 scheduled (free plan max 10).
YouTube backlog (never posted there): Hibachi (38), Rental Counter (43), Level Four (45), Eight Seconds (46), Rocky Road (48), You Are Here (50), Ice Fishing (52), The Doorbell Camera (54). ElevenLabs: this run used ~2.0k credits (two voices + 8 SFX).

## Scheduled 2026-12-19 (production run)
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 56 | Runaway Ramp | 6b264bf76543c7db530f0e66 | scheduled on Buffer 12-21 18:00 CT TikTok only (post 6b264bfe4d1fecd24a9c4fd8); **YouTube copy NOT scheduled** (Old Year has 12-21 12:30); Instagram not linked |
| 57 | Denise | 6b2650d88802ed390b7e0e24 | scheduled on Buffer 12-22 10:00 CT TikTok (post 6b2650e187352906be144c73), **13:15 CT YouTube** (post 6b2650e226775268ff403682, 24 h 45 min after Old Year's 12:30); Instagram not linked |

Next free slot: 2026-12-22 18:00 CT (YouTube already used on 12-22 by Denise; next YouTube no earlier than 12-23 13:50 CT). Buffer queue at ~03:40 CT: TikTok 8, YouTube 4 scheduled (free plan max 10).
YouTube backlog (never posted there): Hibachi (38), Rental Counter (43), Level Four (45), Eight Seconds (46), Rocky Road (48), You Are Here (50), Ice Fishing (52), The Doorbell Camera (54), Runaway Ramp (56). ElevenLabs: this run used ~1.75k credits (two voices + 10 SFX); ~14.9k left until the reset around 12-23.

## Scheduled 2026-12-20 (production run)
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 58 | The Doggy Bag | 6b279e477d05501a253c16dc | scheduled on Buffer 12-22 18:00 CT TikTok only (post 6b279e52ba690c34a134449f); **YouTube copy NOT scheduled** (Denise has 12-22 13:15); Instagram not linked |
| 59 | Tarp It | 6b27a4c43bc763acbf481dad | scheduled on Buffer 12-23 10:00 CT TikTok (post 6b27a4cd544619e160fa79d7), **14:00 CT YouTube** (post 6b27a4ce544619e160fa79d8, 24 h 45 min after Denise's 13:15); Instagram not linked |

Next free slot: 2026-12-23 18:00 CT (YouTube already used on 12-23 by Tarp It; next YouTube no earlier than 12-24 14:45 CT). Buffer queue at ~03:40 CT: TikTok 7, YouTube 4 scheduled (free plan max 10).
YouTube backlog (never posted there): Hibachi (38), Rental Counter (43), Level Four (45), Eight Seconds (46), Rocky Road (48), You Are Here (50), Ice Fishing (52), The Doorbell Camera (54), Runaway Ramp (56), The Doggy Bag (58). ElevenLabs: this run used ~1.94k credits (two voices + 10 SFX).

## Scheduled 2026-12-21 (production run)
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 60 | The Bouquet | 6b28f1d1730e7a237eab06d2 | scheduled on Buffer 12-23 18:00 CT TikTok only (post 6b28f1d874b60a0da1ec2ca0); **YouTube copy NOT scheduled** (Tarp It has 12-23 14:00); Instagram not linked |
| 61 | On Your Head | 6b28f7b87d70476569f2cd5a | scheduled on Buffer 12-24 10:00 CT TikTok (post 6b28f7c45a04c29f7db50778), **14:45 CT YouTube** (post 6b28f7c43d42667f066a4e03, 24 h 45 min after Tarp It's 14:00); Instagram not linked |

Next free slot: 2026-12-24 18:00 CT (YouTube already used on 12-24 by On Your Head; next YouTube no earlier than 12-25 15:30 CT). Buffer queue at ~04:00 CT: TikTok 7, YouTube 4 scheduled (free plan max 10). No new Buffer errors since 12-16.
YouTube backlog (never posted there): Hibachi (38), Rental Counter (43), Level Four (45), Eight Seconds (46), Rocky Road (48), You Are Here (50), Ice Fishing (52), The Doorbell Camera (54), Runaway Ramp (56), The Doggy Bag (58), The Bouquet (60). ElevenLabs: this run used ~2.08k credits (two voices + 10 SFX); ~11k left until the reset around 12-23.

## Scheduled 2026-12-22 (production run)
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 62 | Drop and Hook | 6b2a47b775fec7f5924c7415 | scheduled on Buffer 12-24 18:00 CT TikTok only (post 6b2a47bd7b2848b682e1e74b); **YouTube copy NOT scheduled** (On Your Head has 12-24 14:45); Instagram not linked |
| 63 | Chili Cook-Off | 6b2a538573f41af2a045d9e9 | scheduled on Buffer 12-25 10:00 CT TikTok (post 6b2a53900a319e7d228762f8), **15:30 CT YouTube** (post 6b2a53910a319e7d228762fa, 24 h 45 min after On Your Head's 14:45); Instagram not linked |

Next free slot: 2026-12-25 18:00 CT (YouTube already used on 12-25 by Chili Cook-Off; next YouTube no earlier than 12-26 16:15 CT). Buffer queue after this run: TikTok 7, YouTube 4 scheduled (free plan max 10). No new Buffer errors since 12-16. Metricool: nothing scheduled 12-22..12-25 (December limit used up).
YouTube backlog (never posted there): Hibachi (38), Rental Counter (43), Level Four (45), Eight Seconds (46), Rocky Road (48), You Are Here (50), Ice Fishing (52), The Doorbell Camera (54), Runaway Ramp (56), The Doggy Bag (58), The Bouquet (60), Drop and Hook (62). ElevenLabs: this run used ~2.0k credits (two voices + 10 SFX); ~9k left until the reset around 12-23.

Stats run 2026-12-23: **The Doggy Bag (ep 58) FAILED on TikTok** — Buffer post 6b279e52ba690c34a134449f (due 12-22 18:00 CT) status error: "The media for this post hit some delays while processing. Please retry the post." It never went out on any network. Re-post it on TikTok in the next free slot (asset from the 12-20 run; re-upload videos/ep058_the_doggy_bag.mp4 if the asset is the problem). Also: nothing is scheduled after Chili Cook-Off (12-25 10:00 TT / 15:30 YT).

## Production run 2026-12-24 — BLOCKED again (ElevenLabs)
ElevenLabs voice for Hurry Hard refused: "Your subscription has a failed or incomplete payment. Complete the latest invoice to continue usage." (account status past_due, ~9k credits left but unusable). Hurry Hard and Stop, Slow stay `approved` in QUEUE.md, not made.
Doggy Bag (ep 58) re-posted from a fresh upload (asset 6b2cdc856d3bd61a11270b2a): TikTok 12-25 18:00 CT (post 6b2cdc8d2880381f1945a456), YouTube 12-26 16:20 CT (post 6b2cdc94fbf01ead73ff4dbe, 24 h 50 min after Chili Cook-Off's 15:30). Old errored post 6b279e52ba690c34a134449f left in place.
Next free slot: 2026-12-26 10:00 CT (YouTube on 12-26 used by Doggy Bag; next YouTube no earlier than 12-27 17:10 CT). Buffer queue: TikTok 4, YouTube 3 scheduled.
YouTube backlog (never posted there): Hibachi (38), Rental Counter (43), Level Four (45), Eight Seconds (46), Rocky Road (48), You Are Here (50), Ice Fishing (52), The Doorbell Camera (54), Runaway Ramp (56), The Bouquet (60), Drop and Hook (62).

## Stats run 2026-12-24 — Doggy Bag duplicate warning
The Doggy Bag's original TikTok post (Buffer 6b279e52ba690c34a134449f, 12-22 18:00) shows "error" in Buffer, but the video **is live on TikTok** (Metricool has it from 12-22 18:02 CT, same caption, 211 views at ~37 h).
So the TikTok re-post **6b2cdc8d2880381f1945a456 (12-25 18:00 CT) would post the same video twice** — asked Bill whether to delete it or keep it. Don't treat a Buffer TikTok "media processing" error as proof it never went out: check Metricool's TikTok posts (TKPO02/TKPO05) for the caption first.
The YouTube re-post 6b2cdc94fbf01ead73ff4dbe (12-26 16:20 CT) is Doggy Bag's first YouTube copy and is fine.

## Production run 2026-12-25 — BLOCKED again (ElevenLabs)
Voice for Hurry Hard refused again (1 attempt, no charge): "Your subscription has a failed or incomplete payment. Complete the latest invoice to continue usage." Account status still past_due (~9k credits left, unusable).
Hurry Hard and Stop, Slow stay `approved` in QUEUE.md, not made. Nothing new scheduled.
Buffer at ~02:50 CT: Chili Cook-Off TikTok 12-25 10:00 + YouTube 15:30; Doggy Bag TikTok re-post 12-25 18:00 (duplicate question still open with Bill) + YouTube 12-26 16:20. Drop and Hook went out 12-24.
Next free slots: 2026-12-26 10:00 and 18:00 CT (YouTube on 12-26 used by Doggy Bag; next YouTube no earlier than 12-27 17:10 CT). A retry check-in is set for 12-25 ~13:00 CT.

## Retry 2026-12-25 13:00 CT — ElevenLabs paid, production resumed
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 64 | Hurry Hard | 6b2ec6687a06cb8c39806574 | scheduled on Buffer 12-26 10:00 CT TikTok (post 6b2ec6746a8dfd2bf7e83071), **12-27 17:10 CT YouTube** (post 6b2ec6753b7750b7eaae215d, 24 h 50 min after Doggy Bag's 12-26 16:20); Instagram not linked |
| 65 | Stop, Slow | 6b2ecca710d868e3ebd499b4 | scheduled on Buffer 12-26 18:00 CT TikTok only (post 6b2eccae1190b2fe84ba27ad); **YouTube copy NOT scheduled** (Doggy Bag has 12-26, Hurry Hard 12-27 17:10); Instagram not linked |

Next free slot: 2026-12-27 10:00 CT (YouTube on 12-27 used by Hurry Hard; next YouTube no earlier than 12-28 17:45 CT). Buffer queue after this run: TikTok 5 (Chili Cook-Off and Doggy Bag repost due today), YouTube 3. ElevenLabs: account active again (Bill paid ~12-25 midday), this run used ~1.9k credits (two voices + 10 SFX).
YouTube backlog (never posted there): Hibachi (38), Rental Counter (43), Level Four (45), Eight Seconds (46), Rocky Road (48), You Are Here (50), Ice Fishing (52), The Doorbell Camera (54), Runaway Ramp (56), The Bouquet (60), Drop and Hook (62), Stop, Slow (65).

## Production run 2026-12-26
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 66 | Thirty-Seven Cents | 6b2f88f91d8c8e1d2d31e848 | scheduled on Buffer 12-27 10:00 CT TikTok (post 6b2f89042b0a87107430b1ab), **12-28 18:00 CT YouTube** (post 6b2f890520526577bbb81455, 24 h 50 min after Hurry Hard's 12-27 17:10); Instagram not linked |
| 67 | The Food Truck | 6b2f8e55514d5c2662e47acf | scheduled on Buffer 12-27 18:00 CT TikTok only (post 6b2f8e5d1190b2fe84f8b6f2); **YouTube copy NOT scheduled** (Hurry Hard 12-27 17:10, Thirty-Seven Cents 12-28 18:00); Instagram not linked |

Next free slot: 2026-12-28 10:00 CT (YouTube on 12-28 used by Thirty-Seven Cents; next YouTube no earlier than 12-29 18:50 CT). Buffer queue after this run: TikTok 4, YouTube 3 scheduled. Metricool: nothing scheduled 12-26..12-29. ElevenLabs: this run used ~2.0k credits (two voices + 10 SFX).
Old errored YouTube posts (Hibachi, Rental Counter, Level Four, Eight Seconds) and the Doggy Bag TikTok error are still sitting in Buffer as "error"; nothing re-posted.
YouTube backlog (never posted there): Hibachi (38), Rental Counter (43), Level Four (45), Eight Seconds (46), Rocky Road (48), You Are Here (50), Ice Fishing (52), The Doorbell Camera (54), Runaway Ramp (56), The Bouquet (60), Drop and Hook (62), Stop, Slow (65), The Food Truck (67).

## Production run 2026-12-27
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 68 | Out of Hours | 6b30dad5f18b2803f4db54ee | scheduled on Buffer 12-28 10:00 CT TikTok (post 6b30dae0099bea9d03f1eca5), **12-29 18:50 CT YouTube** (post 6b30dae17b4f623d925abf08, 24 h 50 min after Thirty-Seven Cents' 12-28 18:00); Instagram not linked || 69 | Shake It | 6b30df522e3fff490bfae3e9 | scheduled on Buffer 12-28 18:00 CT TikTok only (post 6b30df5a3e18cd50049d07bf); **YouTube copy NOT scheduled** (Thirty-Seven Cents 12-28 18:00, Out of Hours 12-29 18:50); Instagram not linked |

Next free slot: 2026-12-29 10:00 CT (YouTube on 12-29 used by Out of Hours 18:50; next YouTube no earlier than 12-30 19:40 CT). Buffer queue after this run: TikTok 4, YouTube 3 scheduled. Metricool: nothing scheduled 12-27..12-30 (December limit used up; resets 01-01). ElevenLabs: this run used ~2.0k credits (two voices + 10 SFX).
YouTube backlog (never posted there): Hibachi (38), Rental Counter (43), Level Four (45), Eight Seconds (46), Rocky Road (48), You Are Here (50), Ice Fishing (52), The Doorbell Camera (54), Runaway Ramp (56), The Bouquet (60), Drop and Hook (62), Stop, Slow (65), The Food Truck (67), Shake It (69).

## Production run 2026-12-28
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 70 | Night Crew | 6b322e91dfde51dd694a0acb | scheduled on Buffer 12-29 10:00 CT TikTok (post 6b322e9d292e10551fcc4549), **12-30 19:40 CT YouTube** (post 6b322e9e292e10551fcc454b, 24 h 50 min after Out of Hours' 12-29 18:50); Instagram not linked |
| 71 | Year, Make and Model | 6b323406238beac1b2279475 | scheduled on Buffer 12-29 18:00 CT TikTok only (post 6b32340e71989f3988108a50); **YouTube copy NOT scheduled** (Out of Hours 12-29 18:50, Night Crew 12-30 19:40); Instagram not linked |

Next free slot: 2026-12-30 10:00 CT (next YouTube no earlier than 12-31 20:30 CT). Buffer queue after this run: TikTok 4, YouTube 3 scheduled. Metricool: nothing scheduled 12-28..12-31 except an old Shower #47 draft (December limit used up; resets 01-01). ElevenLabs: this run used ~2.1k credits (two voices + 10 SFX).
QUEUE.md has no approved scripts left (both picks this run were random).
YouTube backlog (never posted there): Hibachi (38), Rental Counter (43), Level Four (45), Eight Seconds (46), Rocky Road (48), You Are Here (50), Ice Fishing (52), The Doorbell Camera (54), Runaway Ramp (56), The Bouquet (60), Drop and Hook (62), Stop, Slow (65), The Food Truck (67), Shake It (69), Year, Make and Model (71).

## Production run 2026-12-29
| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 72 | Two Dollar Ticket | 6b337d8738c905d7d84ad6c0 | scheduled on Buffer 12-30 10:00 CT TikTok (post 6b337d927ea0379e222f7788), **12-31 20:30 CT YouTube** (post 6b337d9328d8733306fbfe21, 24 h 50 min after Night Crew's 12-30 19:40); Instagram not linked |
| 73 | Engine Brake | 6b33841e720ff4eb2bf19235 | scheduled on Buffer 12-30 18:00 CT TikTok only (post 6b338425540cfa94439a26bc); **YouTube copy NOT scheduled** (Night Crew 12-30 19:40, Two Dollar Ticket 12-31 20:30); Instagram not linked |

Next free slot: 2026-12-31 10:00 CT (next YouTube no earlier than 01-01 21:20 CT). Buffer queue after this run: TikTok 4, YouTube 3 scheduled. Metricool: nothing scheduled 12-29..01-01 except the old Shower #47 draft (December limit used up; resets 01-01). ElevenLabs: this run used ~2.0k credits (two voices + 10 SFX).
Note: Buffer's URL upload for ep 73 failed twice with 503 right after the push (raw URL already returned 200); worked on the 3rd try a minute later. Direct file upload (uploads.buffer.com) is blocked by this environment's network allowlist. An unused "processing" asset 6b3383d94fa709dd83890131 was left from that attempt.
QUEUE.md has no approved scripts left (both picks this run were random).
YouTube backlog (never posted there): Hibachi (38), Rental Counter (43), Level Four (45), Eight Seconds (46), Rocky Road (48), You Are Here (50), Ice Fishing (52), The Doorbell Camera (54), Runaway Ramp (56), The Bouquet (60), Drop and Hook (62), Stop, Slow (65), The Food Truck (67), Shake It (69), Year, Make and Model (71), Engine Brake (73).

## Production run 2026-12-30
**NEW: Buffer refused YouTube at scheduling time:** "Automatic publishing to YouTube is not available on the Free plan right now. Use notification scheduling (Notify Me) instead, or upgrade your plan." So no YouTube copy can be auto-scheduled through Buffer any more (Night Crew YT 12-30 19:40 and Two Dollar Ticket YT 12-31 20:30, created earlier, are still "scheduled" — check whether they go out). Out of Hours YT (12-29 18:50) shows error: "daily posting limit". Bill decides: upgrade Buffer, use Notify Me (he posts by hand), or move YouTube back to Metricool when its limit resets 01-01.

| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 74 | Slide the Tandems | 6b34cf4e18d990040cb3ac8c | scheduled on Buffer 12-31 10:00 CT TikTok only (post 6b34cf5cea7c68aecb0d7efe); YouTube refused (free plan); Instagram not linked |
| 75 | Ten Items or Less | 6b34d8ce18d990040cb3bd17 | scheduled on Buffer 12-31 18:00 CT TikTok only (post 6b34d8d883506ddadd34ad45); no YouTube (free plan); Instagram not linked |

Next free slot: 2027-01-01 10:00 CT. QUEUE.md has no approved scripts left (both picks this run were random). ElevenLabs: this run used ~1.85k credits (two voices + 9 SFX).
YouTube backlog (never posted there) now also includes Out of Hours (68, failed), Slide the Tandems (74), Ten Items or Less (75).

## Production run 2026-12-31
**Metricool's monthly limit resets 01-01, so per Bill's rotation rule episodes alternate Metricool / Buffer again** (Metricool: 4 network posts per episode, 20/month = 5 episodes in January).
- Ep 76 The Bird Count -> **Metricool** 2027-01-01 10:00 CT, Instagram + TikTok + YouTube + Facebook (post 495817947). January Metricool count after it goes out: 4 of 20.
- Buffer YouTube errors since last run: Night Crew's Short (12-30 19:40) failed "daily posting limit". Two Dollar Ticket's Short (12-31 20:30) still "scheduled".

| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 77 | Coat Check | 6b362876d4a4df948b05e3c7 | scheduled on Buffer 2027-01-01 18:00 CT TikTok only (post 6b36287e1ce30ac4b7669a47); rotation episode (Metricool had ep 76) |

Next free slot: 2027-01-02 10:00 CT (next in rotation: Metricool). QUEUE.md has no approved scripts left (both picks this run were random). ElevenLabs: this run used ~2.15k credits (two voices + 10 SFX).

## Production run 2027-01-01
- Ep 78 Winter Break -> **Metricool** 2027-01-02 10:00 CT, Instagram + TikTok + YouTube + Facebook (post 497461233). January Metricool count once it goes out: 8 of 20 (Bird Count 4 + this 4).
- Buffer YouTube errors since last run: Two Dollar Ticket's Short (12-31 20:30) failed "daily posting limit" — never on YouTube.

| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 79 | I Meant to Do This in October | 6b37762372f9a1108d00e7ec | scheduled on Buffer 2027-01-02 18:00 CT TikTok only (post 6b37762b5871fb99d555c1d7); rotation episode (Metricool had ep 78) |

Next free slot: 2027-01-03 10:00 CT (next in rotation: Metricool). QUEUE.md has no approved scripts left (both picks this run were random). ElevenLabs: this run used ~3.98k credits (two voices ~3.8k + 10 SFX).

## Production run 2027-01-02
- Ep 80 Sticks in the Middle -> **Metricool** 2027-01-03 10:00 CT, Instagram + TikTok + YouTube + Facebook (post 499145927). January Metricool count once it goes out: 12 of 20 (Bird Count, Winter Break, this).

| Ep | Title | Buffer video asset id | Status |
|----|-------|-----------------------|--------|
| 81 | Eleven Foot Eight | 6b38cafb8396a525d2aee197 | scheduled on Buffer 2027-01-03 18:00 CT TikTok only (post 6b38cb036f411e80c7faa0ad); rotation episode (Metricool had ep 80) |

Next free slot: 2027-01-04 10:00 CT (next in rotation: Metricool; 8 of 20 left for January after ep 80). QUEUE.md has no approved scripts left (both picks this run were random). ElevenLabs: this run used ~4.4k credits (two voices ~4.3k + 8 SFX).
