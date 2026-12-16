---
name: "video-style-extractor"
description: "Analyze a reference video (file or link) to extract its editing, animation, script, and music/beat style into a reusable style profile for future video creation."
---

# Video Style Extractor

Use this when the user gives a video file or a video link and wants to learn how it was made: editing rhythm, animation style, script structure, music and beat sync. The output is a **Style Profile** saved so it can be reused when making the next video.

## 1. Get the video

- **Attached file / file on their computer**: stage it into the workspace (device_stage_files if it's in a connected folder). Work on a copy.
- **Link (YouTube, Instagram, etc.)**: the shell usually cannot download from these sites. Do NOT try curl/yt-dlp workarounds. Instead:
  1. Open the link in the browser (preferred browser) and watch it: take screenshots at regular points (every 2-5s, and at every visible cut), read the title, description, chapters, and on-screen text.
  2. Get the transcript if the platform shows one (YouTube: "Show transcript").
  3. If deeper analysis is needed (exact cut timing, beat detection), ask the user to download and attach the file.

## 2. Analyze (file available)

Run these with ffmpeg / Python in the workspace (check what's installed first; skip a step and say so if a tool is missing):

1. **Basics**: `ffprobe` for duration, resolution, aspect ratio, fps.
2. **Cuts / pacing**: `ffmpeg -i in.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null -` to list scene-change timestamps. Compute: total cuts, average shot length, shortest/longest shot, cuts per 10s for each section (hook vs body vs ending).
3. **Frames**: extract a frame at every cut plus every ~2s (`ffmpeg -vf fps=0.5`), make contact sheets (`tile=4x4`), and view them with Read. Look at: typography, colors, layout, transitions, zooms, overlays, B-roll vs talking head, captions.
4. **Motion / animation**: for key moments, extract short frame sequences at full fps (e.g. 0.5s around a transition) to identify the move: whip pan, zoom punch-in, slide, mask reveal, kinetic text pop, shake, speed ramp, 3D/parallax, easing (snappy vs smooth).
5. **Audio**:
   - Separate: `ffmpeg -i in.mp4 -vn -ac 1 -ar 22050 audio.wav`.
   - Beats/tempo: librosa `beat_track` (BPM + beat times) if available; otherwise ffmpeg `astats`/onset energy approximation.
   - Compare cut timestamps against beat times: % of cuts within ±80ms of a beat = beat-sync ratio. Note whether cuts land on every beat, every 2nd/4th beat, or on drops.
   - Voice vs music loudness balance (music ducked under voice? by roughly how much), SFX usage (whooshes on transitions, pops on text, risers before reveals), silence moments.
6. **Script**: transcribe if a speech-to-text tool is available, otherwise use the platform transcript or on-screen captions. Break into: hook (first 3-5s), setup, body beats, payoff, CTA. Note sentence length, tone, pacing in words per minute, pattern interrupts.

## 3. Analyze (link only, no file)

Do steps 3, 4 (from screenshots), and 6 from what the browser shows. Estimate pacing by noting timestamps of visible cuts while scrubbing. Mark every estimated number as **estimated** in the profile.

## 4. Write the Style Profile

Use this structure (markdown). Be concrete and reproducible: numbers, names of effects, exact timings, not vague adjectives.

```
# Style Profile: <short name>
Source: <link or filename> | Analyzed: <date> | Confidence: measured / estimated

## Format
Aspect ratio, resolution, fps, length, platform.

## Script structure
Hook formula (with the actual opening line paraphrased), section breakdown with timestamps, tone, WPM, CTA style.

## Editing & pacing
Avg shot length, cuts per 10s by section, cut types (jump cut, J/L cut, match cut), B-roll ratio, pattern interrupt frequency.

## Animation & motion
Each recurring effect: name, when it's used, duration, easing, how to recreate it (e.g. "zoom punch-in 100%->115% over 6 frames, ease-out, on every emphasis word").

## Visual style
Color palette (hex if measurable), font style, caption style (position, size, word-by-word highlight?), overlays, graphics.

## Music & sound
Genre/mood, BPM, beat-sync ratio, which beats cuts land on, voice/music balance, SFX list and triggers, silence use.

## Recipe (how to recreate)
Step-by-step checklist to make a new video in this style.

## Do / Don't
Key rules that define the style.
```

## 5. Save it for reuse

- If the user has a connected folder for this, save as `video-styles/<style-name>.md` there (create the folder if needed) and tell them where it is. Otherwise send the .md with SendUserFile.
- Also keep/update an index file `video-styles/INDEX.md` listing each profile with one line: name, source, best used for.
- Offer to save the profile into their skills (via propose_skills, as an edit to a "video-style-library" skill) so it's available in every future chat.

## 6. Using a profile later

When the user asks to make a new video "in the style of X" or "like the reference":
1. Load the matching profile (from their folder, attached file, or saved skill).
2. Load the video-making skill if available.
3. Follow the profile's Recipe: write the script with its hook formula and structure, match pacing (shot length, cuts per 10s), reuse its animation moves and caption style, choose music at a similar BPM and sync cuts at the same beat-sync ratio.
4. After making the video, briefly note where the new video matches or differs from the profile.

## Rules
- Never claim to have watched or measured something you didn't. Label estimates.
- Extract the style (techniques, pacing, structure), not the content: don't copy the creator's script, footage, music track, logo, or characters into new videos.
- Keep the profile concise enough to use as instructions (aim for 1-2 pages).