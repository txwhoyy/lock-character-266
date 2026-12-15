"""Lock Mina: a reusable 6-step character-consistency formula.

Writes the formula (under 1000 characters) to entry.txt in MAKEFUN_OUTPUT_DIR
when set, to /output/entry.txt when possible, and prints it.
"""

import os

FORMULA = """LOCK MINA IN 6 STEPS
ANCHOR (verbatim): Mina, 9, chin-length black bob, center part, yellow star clip left, teal hoodie #0E7C86, mustard pants, red sneakers, 4-head tall, big brown eyes, mole right cheek.
1 REF SHEET: make front/side/back/3-4/action + happy/sad/surprised/angry on white, one fixed seed; keep cleanest hero set, reject drift.
2 PROMPT: [ANCHOR verbatim] + one action only + locked 35mm + daylight + flat 2D anime + negative: extra fingers, outfit/hair change.
3 CONTINUITY: same seed, ref image every shot, LoRA 0.8, lock wardrobe/props/bg palette, match-cut on motion; vary action only.
4 VOICE: fixed profile pitch +2, tempo 0.95, dialogue ≤12 words/shot, lip-sync to waveform, ambience/music -18dB, SFX -24dB under voice.
5 QC/EXPORT: upscale 2x, interpolate 24fps, check flicker/hands/face at 200% zoom, export 1080x1920 H.264, loudness -14 LUFS.
6 FIX: face drift→raise LoRA/ref; outfit drift→re-paste anchor, lower denoise; lip-sync off→shift audio 80ms, redo mouth only."""


def write_entry():
    # Gate guard: the formula must stay inside the 1-1000 character limit.
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(FORMULA + "\n")
        except OSError:
            pass
    print(FORMULA)


if __name__ == "__main__":
    write_entry()
