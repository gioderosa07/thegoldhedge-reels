# The Gold Hedge: weekly reel batch (runbook for Claude)

Giovanni (Italian speaker; reply to him in Italian) runs The Gold Hedge, an English-language Instagram page about gold.
Every week Claude prepares 7 reels, one per day at 21:00 Europe/Rome (15:00 New York; the audience is US, UK and Canada), gets his explicit OK
on the batch, then publishes them on Instagram from the cloud, so they go out with his Mac switched off.
TikTok is not part of this. Never publish anything he has not approved in this session.

## 0. Setup
- Attach the repo: add_repo owner `gioderosa07`, repo `thegoldhedge-reels`, access `push`; clone with `git clone --depth 1`.
- Python deps: numpy, opencv-python, pillow, scipy (pip install --break-system-packages if missing), ffmpeg.
- Connectors used: ElevenLabs (custom connector "Elevenlabs MCP") and "Windsor.ai for Social Media" (Instagram account id `17841464863927041`, @thegoldhedge).

## 1. Topics and scripts (do the research yourself, cite everything)

### 1a. The page is EDUCATIONAL (Giovanni's decision, 22 Dec 2026; applies from the batch of 1 Jan 2027 on)
The reels are made days or weeks ahead, so they cannot talk about live data. Real-time news and market reads go on Giovanni's Substack, not here.
Every reel teaches something that stays true whenever it is watched: how gold works, mistakes and traps that come back every year,
and past episodes to learn from (1980, 2008, 2011, 2013, 2020, the 2026 crash...).

Never in a reel: "this week", "tomorrow", "today", a date still to come, the current price, current odds or forecasts, the latest release.
A past event is fine as long as it is told as a lesson with its date ("in 2013...", "on 10 December 2026 gold fell 3.3%"), never as news.

How to pick the 7 topics so they are still WATCHED (measured on the page, Windsor `instagram` connector):

| average watch time | number of reels (to 18 Dec 2026) | median views |
|---|---|---|
| 12 s and over | 5 | 1,730 |
| under 9 s | 6 | 232 |

Correlation between average watch time and views: 0.71. Instagram shows the reel to more people only if the people who got it stayed.
- The two best-held reels of December were already lessons: "the first move after a Fed or CPI release often fades" (16.3 s) and
  "I used to think central bank buying was a safety net under gold" (18.1 s). They told the viewer something they get wrong.
- The textbook explainers failed: "why gold falls when rates rise" (6.1 s), "why a strong dollar weighs on gold" (5.9 s), and so did the
  plain recaps (ECB hike 4.3 s, Fed hike 6.8 s, a COT report 6.8 s, a past drawdown 7.6 s).
- So the test for every educational topic, BEFORE writing a word: can the opening line name a mistake the viewer makes, a belief that is
  wrong, a cost they pay, or a pattern that will catch them again? Open on that, then use the history or the mechanism as the proof.
  "Gold fell 15% in 2013" is a fact; "the mistake that kept people buying gold all the way down in 2013" is a reel.
- Mix per batch of seven: about 3 traps and mistakes (leverage, stops on gaps, chasing the first move, ETF fees, coin premiums,
  buying after a record...), about 2 history lessons (one past episode and what it teaches), about 2 mechanics told from the viewer's side
  (real yields, the dollar, central bank buying, seasonality, how the price is set).
- Never the same topic twice in four weeks; keep a list of the last four weeks' topics and check it.
- A louder hook is not the fix for a weak subject: the 17 Dec reel had the most aggressive hook of the month and the worst retention (4.2 s).

### 1b. Writing them
- Cover the 7 days starting the day after the batch is approved; the topics are timeless, so the day only sets the publishing order.
- Verify every number with a search; every number on screen is historical and carries its year or date. Keep the source list per reel.
  Charts are schematic; only sourced numbers go on screen.
- Script: plain English, 40-55 words, the FIRST words are the hook (they must stop the scroll), one idea per reel, end with a short line the
  viewer can use ("check ...", "remember ...", "next time ..."), never a "watch tomorrow's ..." line.
- Write `storyboards/<YYYY>-w<NN>/<date>-<slug>.json` exactly like `storyboards/2026-w51/*.json`:
  beats (say with *highlight* words, scene), ig_caption, sources, module.
- IG caption style: lowercase, first person, short paragraphs, no bullets, no em dashes, no "Not X. Not Y. Just Z.", one real question at the end,
  then "nfa, just how i read it." Keep opinions mild and factual (it goes out under his name).
- Caption SEO (Instagram search + Google index the caption): the FIRST LINE is the phrase people actually search for that topic
  ("why does gold often fall when interest rates rise?", "what happened to gold in 2013?"), under 60 characters.
  Weave the topic keywords in naturally (gold price, interest rates, central banks, dollar index, pce inflation...), no stuffing.
  30-90 words before the hashtags. Exactly 5 hashtags (Instagram's hard cap), targeted to the topic (#gold #goldprice + 3 specific,
  e.g. #ecb #pce #dxy #xauusd #goldforecast), never the same 5 on every post.
  No engagement bait (no "comment YES", no "tag 3 friends"). A natural "send this to..." line at most once a week, where it fits.

## 2. Voiceovers
- creative_create_flow, then creative_generate_speech per reel: voice_id `bIHbv24MWmeRgasZH58o` (Will - Relaxed Optimist), model `eleven_v4`, generations_count 1.
- creative_get_generations -> take each `preview_url` (host elevenlabsusercontent.com; this workspace cannot download it directly).
- Write `jobs/<id>.json` = {"id": ..., "audio_url": ...}, commit, push. The GitHub Action `fetch-audio` saves `audio/<id>.mp3` within ~30 s; `git pull`.

## 3. Build every reel by hand (same quality as the hand-made reels)
- Engine: `engine/build.py` (read its docstring). Each reel gets hand-made scenes in a module (`storyboards/<week>/mods/<week>.py`,
  see `storyboards/2026-w51/mods/w51.py`): topic-specific drawings (staircases, thermometers, calendars, seesaws, ingots, forecast lines),
  timed to the words with `b['_segs']`. Library scenes are fine where they fit.
- Hook scene: the text itself is the hook, stamped on from frame 0 (no camera bounce, no zoom). Draw a hook scene for that topic, never the
  same hook twice in a week (see `mods/hooks.py`: tug of war, falling ingots, calendar, tree, dollar ceiling...). Give each reel a closing
  scene of its own too, different from the other six.
- Transitions: alternate `'wipe'` and `'push'` on `b['enter']` between scenes. The logo band and the caption band are blanked during a push,
  so a sliding page never crosses them.
- The logo lockup never moves and never zooms, and its ingot is vertically centred on the lettering (the gold plate's misregistration is
  cancelled inside `lockup()` in engine/ink.py; do not reintroduce it).
- Look: two inks only (black + gold) on cream paper, Lora + Inter Display, hand-drawn marker strokes, gold highlighter slabs.
  Keep everything inside x 150-930, nothing touching the caption band (y ~1350-1450). Nothing out of place, no tiny useless labels.
  Calm pace: the viewer must have time to read.
- `python3 engine/build.py <storyboard> audio/<id>.mp3 <outdir> --check` -> look at the sheet, fix every overlap or awkward spacing, repeat.
- Full render without --check, then LOOK at the frames before sending anything: a contact sheet
  (`ffmpeg -ss 3 -i <id>.mp4 -vf "fps=1.5,crop=1080:1500:0:200,scale=240:-1,tile=8x5" -frames:v 1 sheet.png`) plus zoomed crops of any
  crowded moment. Fix every arrow, circle, label or falling object that touches other graphics or text, and any page that crosses the logo
  or caption band. An X or a dashed line drawn deliberately over something is meant to be there; leave it.
- Check loudness (about -15 LUFS).
- Copy to `videos/<id>.mp4` and the cover to `covers/<id>.jpg` (JPEG), commit, push.

## 3b. Follow sign-off (every reel ends with it)
- Research (Dec 2026): sources agree on one ask per reel, tied to a benefit, said out loud AND written on screen, in the top two thirds of the
  frame (the bottom is covered by the Instagram caption and buttons). Evidence on mid-video vs end placement is mixed and mostly from web/ad video,
  so we keep one placement (the end) on every reel and compare follows per reach before changing it.
- Scene `follow` in `storyboards/<week>/mods/follow.py` (slab FOLLOW, @thegoldhedge, 7 ingots, "every day"), identical on every reel.
  Last beat of every storyboard: `{"say": "*Follow* The Gold Hedge | for *one gold read,* every day.", "scene": "follow", "enter": <the other one of wipe/push>}`;
  add `mods/follow.py` to `module`. `|` in `say` is an explicit caption break (the first caption is "Follow The Gold Hedge").
- Voice: the spoken line is one fixed clip, `audio/cta-follow.mp3` (Will, eleven_v4), reused on every reel, so do not generate it again.
  Build `<id>.wav` = reel voiceover + 0.55 s silence + the clip (squeeze its comma pause to ~0.16 s, gain -1.2 dB) and pass that to build.py:
  `python3 engine/with_cta.py audio/<id>.mp3 <id>.wav --words <id>.words.json` (words = the `words` list ElevenLabs returns for the take;
  it inserts 0.26 s where a sentence ends with almost no pause, so the aligner cuts on sentence ends). Never write "p.m." in a `say`
  (the aligner counts the dot as a sentence end): write "PM".
  Keep the comma pause short: a pause longer than a real sentence gap makes the beat aligner cut in the wrong place. After every build check
  that the last cut sits where the spoken CTA starts (voiceover length + 0.55 + 0.15 + 0.28 x number of original beats, about).
- The closing scenes must not depend on the scene length D (a sign-off now follows them): use `dv(b, D)` from `mods/hooks.py`.
- The caption already ends with one real question; do not add a second ask there.

## 3c. Motion direction (from the reference video Giovanni sent on 19 Dec 2026; applies to every reel from now on)
The reference is a 74 s explainer on why AI animation looks cheap and what a director decides before drawing. Its look (dark, glowing) is NOT ours:
keep cream paper, two inks, hand-drawn marker. Take only the method. Everything below was read from its on-screen text and frames (not from its audio).

Core idea: left alone, the model picks the safest option every time, and a thousand safe choices make one boring video. A longer prompt does not fix it;
deciding the movement, the light and the sound BEFORE building does. So before writing a scene, write down for each beat four things:

| track | the question to answer before drawing |
|---|---|
| movement | what moves, how fast at the start and the end, what is the one thing that stays still |
| light | which single thing is the brightest / most inked spot, so the eye knows where to go |
| camera | in our case: none. The logo and the frame never move; do the work with the elements, not the camera (storyboard `"camera": "none"` switches off the page drift in build.py) |
| sound | which sound, on which frame, and how it changes from the one before (never the same sound pattern twice in a week) |

Rules taken from it, with what they mean in our engine:
1. **Start with movement, never one steady speed.** Nothing real moves at a constant speed. Use ease-in/ease-out (`ein`, `eout`, `eout2`, `ease`, in `engine/ink.py`) on every
   drop, slide, stroke and count-up; no linear motion except a deliberate ticking clock. Check by eye on the contact sheet: equal spacing between
   successive frames of a move means it is linear and must be changed.
2. **Pull back before the move (anticipation).** A big move starts with a small opposite move: an ingot lifts a few px before it falls, a slab shrinks
   2-3 % before it slams in, a pen stroke starts slightly behind the line. Keep it small and calm (our pace stays slow).
3. **The body stops, the parts don't (follow-through).** When the main shape lands, the secondary parts keep going a beat longer: dust or ink specks
   settle, the small ingot rocks once, an arrowhead overshoots and returns, an underline finishes after the word. Never everything stopping on the same frame.
4. **One bright spot per scene.** The eye goes to the brightest thing; if everything is equally loud it has nowhere to go. Per scene there is exactly one
   gold slab / one gold number as the focus, the rest in black line or faded. Do not highlight three things at once.
5. **Leave out what the brain reads as fake.** Perfect symmetry, identical copies in a grid, mechanically even spacing, shapes that look stamped.
   Vary size, angle and timing a little (our hand jitter is for this); no identical element repeated with the same delay.
6. **Then sound, designed with the picture.** Sound carries the weight: a slam without a thud looks light. Each hit gets its sound on the same frame,
   different families per reel, and the hook sound is decided together with the hook visual, not added after.
7. **One idea per reel; decide it all before frame one.** The four tracks above go into the storyboard (in `notes`, one line per beat) before any scene is coded.

Checks before sending (add to the frame check): (a) no linear move, (b) every landing has a follow-through, (c) one focal point per scene,
(d) no identical repeated elements, (e) every visible hit has a sound on its frame.
Source: Disney animation principles (Thomas and Johnston, "The Illusion of Life", 1981) as shown in the reference. Do not copy the reference's visuals or wording.

## 4. Ask for the OK (mandatory)
- Send Giovanni the 7 mp4 files (SendUserFile) plus a short kit (captions, sources) and ask him in Italian for an explicit OK on this batch.
- If he asks for changes, change those reels and send them again. Publish nothing without his OK for these specific reels.

## 5. After the OK: schedule and publish
- One cloud scheduled task per reel: `create_trigger` with `run_once_at` = `<date>T21:00:00[Europe/Rome]`, no `requires_local_device`,
  push notifications on. Never `send_later` and never bound to his Mac: those only fire with the Mac awake.
- Write the whole post into the task's prompt, so it needs no repo access: account `17841464863927041`,
  video_url `https://gioderosa07.github.io/thegoldhedge-reels/videos/<id>.mp4`
  (fallback `https://raw.githubusercontent.com/gioderosa07/thegoldhedge-reels/main/videos/<id>.mp4`), the matching covers/<id>.jpg,
  is_ai_generated = true, and the caption and the sources comment copied out in full between markers.
- The task publishes that one post with instagram_create_video_post, adds the sources as the first comment (instagram_create_comment),
  tells him in Italian in one line that it is live with the link, and does nothing else.
- If a post fails, retry once; if it still fails, tell him and attach the video so he can post it by hand.

## 6. Measure it every week (before picking the next topics)
Read the last 30 days from the Windsor `instagram` connector before writing the new batch, and let the numbers pick the next topics.
Fields: `timestamp, media_product_type, media_shortcode, media_views, media_reach, media_reel_avg_watch_time` (milliseconds),
`media_reel_skip_rate, media_saved, media_shares, media_like_count`. Filter to `media_product_type = REELS`; the carousel is a different format.

- `media_follows` comes back EMPTY for this account, so per-reel follower attribution is not available: judge conversion by the account's
  total follower count over time, not per reel.
- `media_comments_count` counts our own sources comment, so subtract one per reel before calling anything "engagement".
- The trial plan only holds 30 days of history, so keep a running note of each week's numbers in the message to Giovanni.
- Report to him in one line: median views, median average watch time, and whether watch time went up or down against the week before.
- Benchmarks as of 18 Dec 2026, over 11 reels: 11,936 views, 9,560 reach, 134 likes, 92 saves, 52 shares, median 1,249 views,
  median average watch 8.4 s. Beat the watch time first; views follow it.
- The follow sign-off added 4 s to every reel from 18 Dec. If median average watch time drops the week after, cut the sign-off to about 2 s
  (drop the ingot row, keep FOLLOW and the handle) rather than keeping a sign-off that costs reach.
