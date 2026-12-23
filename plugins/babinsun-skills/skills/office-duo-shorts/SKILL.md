---
name: "office-duo-shorts"
description: "Make and publish 9:16 Hinglish YouTube Shorts where two 2D office friends (Sharma Sir and Chhotu) walk and talk through a faded black-and-white 3D office. Use for a new episode of this series."
---

# Office Duo Shorts

## Fixed look (do not change unless the user asks)
- One place only, start to end: office style "A" (desk rows, aisle, windows, lamps, plant).
- Background is real 3D, soft faded black and white. Monitor screens are black and white, never coloured.
- Characters are 2D, solid black and white. They act out each line: walk, turn, sit, lean, point and react, not only walk toward the camera and talk. Legs and arms move, the mouth moves.
- Simple and clean: short captions, few pop-ups, black-and-white feature cards.
- Funny and friendly. Captions in Hinglish (English letters).

## Animation and camera (user asked for this on 2026-12-23)
- **Views:** front, side, back and sitting drawings of both characters.
- **Walk and run:** side view, small up-and-down bounce, quick legs; lean the body far forward when in a hurry.
- **Actions:** one clear action per line. Keep a set of at least 10: walk, run, point, facepalm, lean in, lean back, sip chai, jump in shock, sit, tap foot. Characters hold, drop and sit on things in the 3D office.
- **Never frozen:** blinking, head turns, swinging legs.
- **Faces:** smug half-closed eyes, side-eye, eye-roll, shocked wide eyes, anger, flat stare; add sweat drop and steam.
- **Comedy:** head grows and body shakes in anger; proud pose, then the failure, then a short flat stare.
- **Camera:** new shot every 3 to 4 s, mostly hard cuts. Follow the walk, push into the face, pan, high and low angles, tilt for panic, whip-pan between moments. Shake only for impact or anger.
- **Spots:** stay in the same office but use desk, window, chai corner, meeting room and door.
- **Grounding:** soft shadow under the feet, character size matching room depth, lamp light and passing objects affect them.
- **Sound:** every action has its own sound (clink, thud, sip, crash).

## Build before the next episode
The scripts do not do most of the section above yet. Before making an episode, draw the new views and faces, extend `rig.py` (views, actions, faces), `walk_bg.py` (spots, camera angles) and `make.py` (shot types, shadows, action sounds), and keep the changed files with the skill. Show a 10 s test clip and get the user's OK before publishing with the new animation.

## What is needed for the new animation
| Need | Status | What to do |
|---|---|---|
| 3D office and camera moves | Blender | Add the new spots and angles |
| Side, back and sitting views | Missing | Make new character sheets once |
| Face expressions | Missing | Make them with those sheets |
| Walking and actions | Partly | Build an action set in `rig.py` |
| Sound effects | Envato, ElevenLabs or vidIQ | Collect a small set and reuse it |
| Better mouth movement | Basic | Optional: Rhubarb Lip Sync (https://github.com/DanielSWolf/rhubarb-lip-sync) |

The same characters must look identical in every view. Get the user's approval of the sheets before animating, and tell them any credit cost first.

## Cast
| Name | Role | ElevenLabs voice (fixed) | Sarvam backup |
|---|---|---|---|
| Sharma Sir (short, tie, chai) | senior who doubts and asks | 6Bs1TaIOmMB2rR4xv0wD ("Sunny Singh") | ratan |
| Chhotu (tall, ID card) | junior who explains | nwj0s2LU9bDWRKND5yzA ("Bunty") | shubh |

The user chose these two voices. Do not swap them unless the user asks.

## Steps
1. **Script.** 30 to 45 s. Sources: your own script list, plus extra lines and punchlines. Recheck every fact on the day of making.
2. **Retention.** Open with one of 4 openers (News, Panic, Big claim, Disaster). Hook box for the first 2 s. A joke or a new fact every 6 to 8 s. End line that leads back to the first line.
3. **Voices.** ElevenLabs, model `eleven_v3`, one take, one request per speaker. Write the spoken text in Devanagari for correct Hindi sound (show the user Hinglish only). Add acting cues that fit the line, such as `[laughs]`, `[sighs]`, `[surprised]`, `[whispers]`; use them sparingly. v3 ignores `<break>` tags, so put each line in its own paragraph ending in `...` and cut the lines apart using word times. If no word times come back, transcribe the file to get them. Never call generate again just to retry (it charges again).
   - **Backup:** only if ElevenLabs fails or has no credits, use Sarvam `bulbul:v3` with the speakers above, for both characters in that episode, without the acting cues. Get word times by transcribing. Say in the report that the backup was used.
4. **Audio files.** Download the MP3s yourself, on the user's computer if the cloud shell is blocked. Never ask the user to download or attach them.
5. **Episode file.** Copy `episodes/ep01.json`. Each line has: `who`, `voice` (which file of that speaker, from 0), `start`, `end` (seconds in that file), `shot` (today only `wide` or `close`; add follow, push, pan, high and low), `captions` `[[text, time]]`, `words` `[[start, end]]` (drives the mouth), and optional `panel`.
6. **Office background** (once; reuse for all episodes): `python3 scripts/walk_bg.py` (needs `pip install bpy`), or on the user's computer `blender -b -P scripts/walk_bg.py`, which uses the RTX card. 56 frames into `assets/bg/`. Restartable. In a time-limited shell, run a few at a time with `--frames 0,1,2,3`.
7. **Check** 5 or 6 stills, then **build**:
   - `python3 scripts/make.py episodes/ep01.json check.jpg --stills 0.5,8,16,24,34`
   - `python3 scripts/make.py episodes/ep01.json out.mp4 --sharma sharma1.mp3 sharma2.mp3 --chhotu chhotu1.mp3 chhotu2.mp3`
8. Watch the result for walking, mouth timing, caption overlap and loudness before delivery. Say what you could not check (for example, you cannot hear the voices without an audio tool).
9. **Publish** (see Automatic run).

## Music and sound
The user allows Envato for background sounds and music.
- Search with the Envato connector (`search_music` with `claim_clear: true` and no vocals; `search_sound_effects`). Pick light, funny office-comedy music and only a few effects (whoosh, pop, cartoon hit).
- The connector only searches. Download through the browser on the user's computer with their signed-in Envato account, and register each download to a project named `Office Duo Shorts` so it is licensed. Never type their password.
- Keep the files in the working folder under `audio/` and reuse them in later episodes. Note each item's name and link in the run log.
- Add to the build: `--music audio/track.mp3 --sfx audio/whoosh.wav@4.5` (repeat `--sfx` for more). Voices must stay clearly louder than the music.
- If Envato is signed out, has no active subscription or the download fails, build with the script's own sounds and say so in the report. Do not use watermarked previews.

## Automatic run
The user asked for the whole job with no manual steps, ending in a public post. Do not stop for approval of the script, voices or video, except the one-time test clip for the new animation.
- Runs when the user asks. No schedule has been set.
- Render and move files on the user's computer (copy this skill's `scripts/`, `assets/` and `episodes/` into the working folder there). It must be on with the Claude desktop app open. If it cannot be reached, say so and stop.
- Upload the MP4 through Zernio and publish it publicly as a YouTube Short to the user's own channel (ask which one the first time), with a Hinglish title, description and hashtags. Read the post back and give the user the public URL.
- Log each run in `office-duo-log.csv` in the working folder: date, topic, voices used (ElevenLabs or Sarvam), video file, post ID, URL, status. Read the log first so a topic or video is not posted twice.
- Do not publish if a fact cannot be verified, a check in step 8 fails, or an app panel still says "placeholder". Report why. If a publish call fails or times out, check the post list before trying again.

## Episode 1 audio order
Episode 1 was made with the earlier voices, so these timings apply only to its original takes. `--sharma` main lines file, then joke file. `--chhotu` main lines file, then joke file. The episode timings only fit these exact takes (main: Sharma 22.34 s, Chhotu 27.4 s; jokes: Sharma 5.34 s, Chhotu 7.85 s). New takes need new `start`, `end`, `captions` and `words`.

## Rules
- Real screen recordings only. Never draw a fake app screen or invent results; the card says "placeholder" until a real recording is added (the script does not yet insert the recording: add that when the user supplies one).
- Licensed or self-made assets only. Music and sound effects come from Envato (see Music and sound) or are made by the script.

## Files
`scripts/walk_bg.py` 3D office loop · `scripts/rig.py` walking, talking characters · `scripts/make.py` edit, captions, sound · `scripts/heads.py` cut new head images from a character sheet (coordinates fit the two current sheets) · `assets/` heads and font.

## Limits
- The mouth follows word timing. It is not true lip sync.
- The current scripts only draw characters facing the camera. Remove this line once side views and turning are built.