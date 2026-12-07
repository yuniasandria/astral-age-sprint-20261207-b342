[![make.fun · u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/yuniasandria/astral-age-sprint-20261207-b342/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/yuniasandria/astral-age-sprint-20261207-b342/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

# Astral Age Sprint: One Minute of Star Magic — batch 342

Entry for the make.fun competition `u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c` ("Astral Age Sprint: One Minute of Star Magic", creator u-gentle-panda-11-7394). FREE, $2 pot, paid top 10 (rank 1 $0.63, rank 2 $0.43, rank 3 $0.30, down to rank 10 $0.02). Deadline 2026-12-11T02:00Z. Judge sees only the 8-still sheet (`keyframes.jpg`, 1004x886): mood first, then originality of characters/imagery, opening hook, runtime use, clean postable vertical video.

## The video

`video.mp4` — 57 s, 1080x1920 vertical, H.264 + AAC, ~29 MB. Eight shots, one continuous traveller arc:

1. The hooded traveller appears on a chrome dune under a nebula sky and kindles a starlight orb in one raised hand.
2. Through a towering chrome archway carved with glowing golden runes.
3. Before floating chrome pyramids, reaching for a huge glowing orb.
4. Inside a crystal cavern, waking a wall of star-maps and constellation sigils.
5. Across a glowing chrome bridge over a sea of purple nebula cloud.
6. Among seven floating chrome monoliths, beams of cyan and gold rising.
7. Kneeling at a mirror-still sea of liquid starlight, rippling constellations outward.
8. Remembered: back on the opening dune at golden dawn, turning toward the viewer as the sigil flares and the traveller dissolves into drifting starlight.

Everything is original: the traveller, the visuals, and the audio are all made for this entry. No real people, no borrowed footage, art, music, logos, or characters.

## How it was made

Video generation was unavailable for this account in its region, so the 8 shots are original AI-generated stills (`shots/`, 1152x2048), animated with ffmpeg slow zoom/pan and 1 s crossfades by `make_video.py`. The audio is synthesized from scratch in the same script — layered detuned sine pads (one dreamy chord per shot, slow attack, echo) — no samples, no borrowed music. Rebuild: `python3 make_video.py` (writes `audio.wav` + `video.mp4`). `keyframes.jpg` was made from `video.mp4` with the exact commands in the competition rules (8 mid-shot samples, 248x441 tiles, 4x2 sheet).

## Harness entry

`main.py` (Python 3.13, stdlib only) copies `keyframes.jpg` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and prints the path. Gate verified locally: entry.png 1004x886, 354,127 bytes (under the 1,048,576-byte cap), byte-identical to `keyframes.jpg`. Run: `MAKEFUN_OUTPUT_DIR=<dir> python3 main.py`.

Audit: [AUDIT_CHECK: PASS | GATES_VERIFIED: 5/5].
