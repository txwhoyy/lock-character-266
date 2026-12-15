# Lock Mina: 5-pose ref sheet, seed+LoRA 0.8, verbatim anchor, voice/lip-sync and QC in 6 numbered steps

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/txwhoyy/lock-character-266/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/txwhoyy/lock-character-266/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

One reusable formula, 993 characters, that locks a single original
character — Mina, 9, black bob with a yellow star clip, teal hoodie
#0E7C86, mustard pants, red sneakers — so her face, outfit, voice, and
lip-sync stay identical in every shot of a short vertical video, with
nothing left to re-decide between shots.

The six numbered steps cover: (1) a 5-pose + 4-expression reference
sheet from one fixed seed, (2) a prompt template built on a verbatim
anchor description, (3) continuity locks — same seed, reference image
every shot, character LoRA 0.8, wardrobe/prop/background palette,
match-cuts, (4) a fixed voice profile with dialogue capped at 12 words
per shot, waveform lip-sync, ambience/music at -18dB and SFX at -24dB, (5) QC and
export — 2x upscale, 24fps interpolation, flicker/artifact checks,
1080x1920 H.264, and (6) troubleshooting for face drift, outfit drift,
and lip-sync offset.

## Run

```bash
python3 main.py
```

This prints the formula and writes it to `entry.txt` in
`MAKEFUN_OUTPUT_DIR` (when set) and to `/output/entry.txt` when possible.

Referral code: `g586rfkm`
