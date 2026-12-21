# Deadhead Dale — daily Reel studio

Instagram: @deadhead.dale, TikTok: @deadhead_dale, YouTube channel UCo6C8Hw84NQGz8xXAdAnptA, Facebook Page "Deadhead Dale" (1489151724286056) — all on Metricool brand/blogId 8301887 (TikTok, YouTube, Facebook added 2026-11-25). Owner: Bill. Post 2 Reels/day at 10:00 AM and 6:00 PM America/Chicago (since 2026-11-24).

## Format
- Deadpan absurd comedy, low-poly 3D, like @semigenius. Star: Dale (trucker, red DALE cap, mustache, plaid, belly).
- Mix trucking stories and totally random ones (Bill loves the geese / hardware-store episode). Lots of swearing is wanted (fuck, goddamn, shit, bitch, asshole).
- Script: 15–25 short sentences, escalating absurdity, last line leads into the first line (see Endings).
- Swearing (Bill, 2026-11-24): more swears per script, but each must fit naturally where it sits (insults aimed at someone, "for shit", "pissed the fuck off") — never tacked on.
- Swearing (Bill, 2026-11-26, on the Parade Balloon draft): "add more swear words, as always you got to do better" — the first drafts are still too clean. Aim for a swear in most lines (ep14 had 14 in 22 lines), still placed naturally.
- Randomness (Bill, 2026-11-24): scripts must be MUCH more random — non-sequitur jumps (talking animals, objects with lives, surreal swerves), not a linear cause-and-effect plot. Aim 35–50 s after processing.
- Freshness (Bill, 2026-11-30): "you kinda lean towards some of the same few things... we don't want them to get stale." Before writing, skim the last ~10 scripts in IDEAS.md/EPISODES.md and don't reuse their beats. Per batch of 5: Gary in at most 1 script, geese in at most 1, the horse retired for now; cops/courts/lawyers/unions/"charges rent" at most 1; the "been in there since 19xx" gag at most once; vary towns (not Tulsa/Amarillo/Ohio/Kansas every time); vary the insults (not "the ___ son of a bitch" / "pissed the fuck off" in every script); and vary the shape (not always "object talks back -> someone moves in -> Dale ends up somewhere else").
- Endings (Bill, 2026-11-30): the loop must be a transition, not a repeat. Never end by restating line 1. The last line sets up line 1, so when the video restarts the first line plays as the natural next beat (Thermostat: "...his hand starts creeping toward the dial." -> "Dale turns the thermostat up one degree.").
- Voice: ElevenLabs "Monotone Mike" voice_id aWSwMfJOK8iYZivczje6, model eleven_v4, prompt starts "[deadpan, flat, matter-of-fact]", 1 take.
- Caption: hook line + share prompt ("Tag/Send this to someone who...") + ~10 hashtags incl #deadheaddale. Mark isAiGenerated true.

## Workflow
- Ideas: every day 5 new full scripts are appended to IDEAS.md (dated batch, ids like 2026-11-23-A) and sent to Bill. Bill replies with the ones he wants (he may edit lines). Copy picked scripts into QUEUE.md with status `approved`, in his order.
- Production: the nightly run fills the next two free slots (10:00 / 18:00 CT) with the first `approved` items in QUEUE.md, in order. Never invent a new script at production time.
- Running low (Bill, 2026-12-06): "if I don't select a video and we are running out in the queue, go ahead and randomly select one." When the production run finds fewer `approved` items than the slots it needs to fill, it picks the missing ones at random (random.SystemRandom) from existing IDEAS.md scripts. Only ideas from the last 7 days, never one already in QUEUE.md or EPISODES.md, and the freshness rules still apply (e.g. no two Gary or goose episodes back to back). It copies each pick into QUEUE.md as `status: approved (random pick, Bill didn't choose)`, makes it as usual, and says in its notification to Bill which one it picked at random. If there are no eligible ideas, it schedules nothing and tells Bill.
- Episodes 1 and 2 are skipped; studio/ep1.py and ep2.py stay only as code examples.

## Learning from the numbers (Bill, 2026-11-25)
- LEARNINGS.md is the learning log: scoreboard per episode per platform, lessons with confidence, "Rules in force", experiments.
- The daily stats run (7:37 AM CT) pulls Metricool numbers for IG, TikTok, YouTube and Facebook, updates LEARNINGS.md and pushes it.
- The ideas run and the production run read LEARNINGS.md first and apply its "Rules in force". Bill's rules here always win; if the data disagrees with Bill, tell him rather than overriding him.

## Pipeline (all paths absolute under /home/claude/deadhead-dale)
1. `pip install --break-system-packages bpy` (Blender as a module; Workbench renderer, ~1 s/frame on 2 CPUs).
2. Voice: generate via ElevenLabs connector, download content_url mp3 with curl, then
   `ffmpeg -i raw.mp3 -af "silenceremove=start_periods=1:start_threshold=-40dB,atempo=1.15,silenceremove=stop_periods=-1:stop_duration=0.28:stop_threshold=-40dB,apad=pad_dur=0.4" -ar 44100 -ac 1 voices/epN.wav`
3. Write `studio/epN.py` modelled on ep1/ep2/ep3.py: `S` (sentences exactly as voiced), `SHOTS` [(first sentence idx, name)], `SFX` {shot: [(fraction, libname, gain)]}, `build(name, N)`. Kit helpers in studio/kit.py (person, goose, semi, sets, props, camera, expr/talk/walk/arms).
4. Preview: `python3 preview.py epN k 48 0.6` for every shot, contact sheet with sheet.py; fix framing.
5. (Once per session: `pip install --break-system-packages pocketsphinx`, so plan.py gets word-accurate shot cuts and caption times from falign.py; without it, it falls back to guessing from pauses, which can drift 1-2 s.) `python3 plan.py epN voices/epN.wav epN epN_plan.json`; render `./runall.sh epN epN_plan.json /home/claude/deadhead-dale/studio/epN` (2 workers). Keep the turn alive while rendering (background jobs die after the reply ends).
6. Compose: `python3 -c "import comp, epN; comp.compose('epN_plan.json','epN','../voices/epN.wav','../videos/epNNN_slug.mp4', epN.SFX)"`
7. Commit + push video to main. Public URL: https://raw.githubusercontent.com/legojacobs7-tech/deadhead-dale/main/videos/<file>.mp4
8. **Since 2026-12-10 (Bill: "Use Buffer for this") schedule through the Buffer connector, not Metricool — see BUFFER.md** (Metricool free plan hit its monthly post limit; Metricool is now analytics-only). Upload the video with Buffer upload_asset (raw GitHub URL), then one create_post per linked channel at the next free 10:00/18:00 CT slot; clear the BUFFER.md backlog first, in order. If no Buffer channels are linked, schedule nothing and tell Bill. Old Metricool instructions, kept for reference: Schedule with Metricool createScheduledPost to ALL FOUR networks in one post: providers instagram + tiktok + youtube + facebook, media=[raw URL], next free 10:00/18:00 America/Chicago slot.
   - instagramData {type REEL, showReelOnFeed true, isAiGenerated true}
   - tiktokData {title (required, short hook + emoji), privacyOption PUBLIC_TO_EVERYONE, isAigc true}
   - facebookData {type REEL, title "<Hook In Title Case>"}
   - youtubeData {type short, title "<Hook In Title Case> #shorts", privacy public, category COMEDY, madeForKids false, tags [deadhead dale, ...]}
   - Keep the caption itself clean of swears (platform reach); swearing lives in the video.
9. Log the episode in EPISODES.md (number, title, script gist, post time) so jokes don't repeat.

SFX library (sfx/*.wav): see sfx/CATALOG.md for every name and what it sounds like (18 originals + 30 added 2026-12-06 + 19 more since).
- Since 2026-11-25 these are real ElevenLabs sound effects (eleven_text_to_sound_v3, flow 9QreWG26oQ6nGnhLBqxE); the old synth set is kept in sfx/v1_synth/.
- SFX variety (Bill, 2026-12-06: "you need more and better sound effects, it seems to be the same few in every video"). sfx/CATALOG.md lists every effect (48 as of 12-06; 109 as of 12-12). For each episode:
  - Pick sounds that match the action on screen (a knock for a knock, a moo for a cow, a slam for a door), not a generic whoosh/ding.
  - Use at least 12 different effects per episode, and at most 3 whooshes and 3 dings each.
  - Before composing, generate 3–5 NEW effects specific to that script (ElevenLabs, 1 take, trim silence, save to sfx/, add to comp.LIBNAMES and CATALOG.md; add to comp.LONG if it needs more than 2.2 s). The library should keep growing with every episode.
  - Comedy stings (rimshot, scratch, slide, trombone, tada, gasp, laugh) go on punchlines, but no more than about one every few lines.
- SFX volume (Bill, 2026-11-25: they were "super loud"): comp.mix loudness-matches every cue to SFX_DB under the voice, caps cue gains at 1.0, and ducks SFX while Dale talks (SFX_DUCK). Bill then asked (same day) for "right in the middle" between the old loud mix and -14 dB, so it is now SFX_DB = -8 dB, SFX_DUCK = 0.7 (-3 dB). Don't change these without Bill asking. To add a new effect, generate it with ElevenLabs (1 take), trim silence, save as sfx/<name>.wav and add the name to comp.LIBNAMES.
