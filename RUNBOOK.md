# The Gold Hedge: weekly reel batch (runbook for Claude)

Giovanni (Italian speaker; reply to him in Italian) runs The Gold Hedge, an English-language Instagram page about gold.
Every week Claude prepares 7 reels, one per day at 20:00 Europe/Rome, gets his explicit OK on the batch, then publishes them on Instagram.
TikTok is not part of this. Never publish anything he has not approved in this session.

## 0. Setup
- Attach the repo: add_repo owner `gioderosa07`, repo `thegoldhedge-reels`, access `push`; clone with `git clone --depth 1`.
- Python deps: numpy, opencv-python, pillow, scipy (pip install --break-system-packages if missing), ffmpeg.
- Connectors used: ElevenLabs (custom connector "Elevenlabs MCP") and "Windsor.ai for Social Media" (Instagram account id `17841464863927041`, @thegoldhedge).

## 1. Topics and scripts (do the research yourself, cite everything)
- Cover the 7 days starting the day after the batch is approved. Pick topics that stay true for the whole week: scheduled events in that window
  (data releases, central bank meetings), fresh data (World Gold Council, CPI), and evergreen mechanics (real rates, dollar, liquidity).
- Verify every number with a search; keep the source list per reel. Charts are schematic; only sourced numbers go on screen.
- Script: plain English, 40-55 words, the FIRST words are the hook (they must stop the scroll), one idea per reel, end with a short "watch ..." line.
- Write `storyboards/<YYYY>-w<NN>/<date>-<slug>.json` exactly like `storyboards/2026-w51/*.json`:
  beats (say with *highlight* words, scene), ig_caption, sources, module.
- IG caption style: lowercase, first person, short paragraphs, no bullets, no em dashes, no "Not X. Not Y. Just Z.", one real question at the end,
  then "nfa, just how i read it." and about 5 hashtags. Keep opinions mild and factual (it goes out under his name).

## 2. Voiceovers
- creative_create_flow, then creative_generate_speech per reel: voice_id `bIHbv24MWmeRgasZH58o` (Will - Relaxed Optimist), model `eleven_v4`, generations_count 1.
- creative_get_generations -> take each `preview_url` (host elevenlabsusercontent.com; this workspace cannot download it directly).
- Write `jobs/<id>.json` = {"id": ..., "audio_url": ...}, commit, push. The GitHub Action `fetch-audio` saves `audio/<id>.mp3` within ~30 s; `git pull`.

## 3. Build every reel by hand (same quality as the hand-made reels)
- Engine: `engine/build.py` (read its docstring). Each reel gets hand-made scenes in a module (`storyboards/<week>/mods/<week>.py`,
  see `storyboards/2026-w51/mods/w51.py`): topic-specific drawings (staircases, thermometers, calendars, seesaws, ingots, forecast lines),
  timed to the words with `b['_segs']`. Library scenes are fine where they fit.
- Hook scene: the text itself is the hook, stamped on from frame 0 (no camera bounce, no zoom). The logo never moves.
- Look: two inks only (black + gold) on cream paper, Lora + Inter Display, hand-drawn marker strokes, gold highlighter slabs.
  Keep everything inside x 150-930, nothing touching the caption band (y ~1350-1450). Nothing out of place, no tiny useless labels.
  Calm pace: the viewer must have time to read.
- `python3 engine/build.py <storyboard> audio/<id>.mp3 <outdir> --check` -> look at the sheet, fix every overlap or awkward spacing, repeat.
- Full render without --check, check loudness (about -15 LUFS) and a few frames of the mp4.
- Copy to `videos/<id>.mp4` and the cover to `covers/<id>.jpg` (JPEG), commit, push.

## 4. Ask for the OK (mandatory)
- Send Giovanni the 7 mp4 files (SendUserFile) plus a short kit (captions, sources) and ask him in Italian for an explicit OK on this batch.
- If he asks for changes, change those reels and send them again. Publish nothing without his OK for these specific reels.

## 5. After the OK: schedule and publish
- For each reel, send_later into this same session at `<date>T20:00:00[Europe/Rome]`, message: publish reel <id> now.
- When it fires: instagram_create_video_post with account `17841464863927041`,
  video_url `https://raw.githubusercontent.com/gioderosa07/thegoldhedge-reels/main/videos/<id>.mp4`
  (if he has turned on GitHub Pages, prefer `https://gioderosa07.github.io/thegoldhedge-reels/videos/<id>.mp4`),
  cover_url the matching covers/<id>.jpg link, caption = ig_caption, is_ai_generated = true.
  Then add a first comment with the sources (instagram_create_comment) and tell him in one line that it is live.
- If a post fails, retry once; if it still fails, tell him and attach the video so he can post it by hand.
