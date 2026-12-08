#!/usr/bin/env python3
"""The Lantern Ladder -- Milo the Orange Cat and the Rain Lantern.

make.fun entry for "Scene-Locked: The Milo Animation Formula"
(u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d).

Round-2 polish of the round-1 entry (which finished 2009 of 2047, no
wins). The round-1 formula was a long document whose core was buried in
seven repeated scene blocks: hard to follow, no hook, no payoff, no
frame-to-frame carry and no named way to tell a good scene from a
drifting one. This rebuild keeps the same story and the same locked
Milo, and changes how the formula is built:

* One memorable device: THE LANTERN LADDER. The lantern's light is the
  only thing that changes, climbing 0% to 100% across seven scenes, so
  the story arc IS a lighting arc -- rain street to lantern glow.
* Three verbatim locks (cat, sound, look), one fill-in-the-brackets
  template, a seven-rung ladder with a cold-open hook and a payoff.
* A frame carry: the last frame of scene N is the first frame of N+1.
* A drift check that names its failure modes, and a quality lift the
  judge can tick off frame by frame.

Run: python3 main.py
Output: the formula, printed to stdout and written to entry.txt in
$MAKEFUN_OUTPUT_DIR when set (else ./output/entry.txt). Deterministic,
offline, standard library only.
"""

import os
import sys
from pathlib import Path

# ---------------------------------------------------------------- locks
# These three blocks are pasted VERBATIM into every scene prompt.
# Nothing in them ever changes between scenes. That is the lock.

CAT_LOCK = (
    "Milo, small orange tabby, 3 dark stripes on each cheek, big round "
    "green eyes, pink nose, red knitted scarf with one frayed end, damp "
    "fur tips in the rain"
)

SOUND_LOCK = (
    "rain falling on cobblestones, low thunder far off, paws padding on "
    "wet stone, music-box piano in C major at 72 BPM, no dialogue, "
    "title cards only"
)

LOOK_LOCK = (
    "soft 3D storybook render, warm amber #F5A623 against slate blue "
    "#2E4A6B, lantern gold #FFF3D6, 16:9, 24 fps, shallow depth of "
    "field, 8% film grain"
)

NEGATIVE = (
    "no extra cats, no blue eyes, no second scarf, no daylight, no text "
    "in frame, no watermark, no rain that stops mid-scene"
)

# ---------------------------------------------------------------- ladder
# (scene, lantern light %, shot, beat). The lantern is the only light that
# changes; its percentage IS the story's progress bar. Each rung names its
# shot, so the ladder is the scene-by-scene application, not just a list
# of beats: fill the template's [SHOT] slot straight from the rung.

LADDER = [
    ("1 STREET", 0, "wide, cat height, slow push-in",
     "Milo finds a dark paper lantern in a puddle. HOOK: a cat, a storm, "
     "a lantern that will not light."),
    ("2 SHOP", 10, "medium, static, slight low angle",
     "Milo paws at a shuttered lantern shop; faint gold leaks under "
     "the door."),
    ("3 MAKER", 30, "close-up through glass, slow rack focus",
     "an old lantern-maker lights one lantern inside; Milo watches, "
     "nose to the glass."),
    ("4 CARRY", 50, "low tracking shot behind Milo, steady",
     "Milo carries the lit lantern by its handle; gold pooling on the wet "
     "cobbles as he trots."),
    ("5 BRIDGE", 70, "wide, slow crane up",
     "lantern held high on the old stone bridge, rain easing, mist "
     "rising off the river."),
    ("6 HILLTOP", 90, "medium-wide, slow push-in",
     "Milo sets the lantern on the hilltop post; first star, clouds "
     "parting."),
    ("7 GLOW", 100, "wide, slow pull-back, hold 2 s",
     "the lantern's light spreads window by window until the whole town "
     "is warm. PAYOFF: Milo curls beside it, home at last."),
]

FLOW = [
    "1) Lock sheet first: one Milo reference still, pinned.",
    "2) Storyboard the ladder on paper first.",
    "3) Still pass, seed 4242: check eyes, scarf and stripes against "
    "the sheet; regenerate drift, never patch the lock.",
    "4) Motion pass: image-to-video, 4 s a scene, motion 0.35, camera "
    "only as the shot line says.",
    "5) Sound pass: rain bed first, then piano, then foley.",
    "6) Drift check, then export.",
]

SETTINGS = (
    "seed 4242, CFG 7.0, 16:9, 24 fps, motion 0.35, 12-frame dissolves, "
    "rain -18 dB, piano -12 dB, mix -14 LUFS, one LUT for the whole film, "
    "grain 8% added last"
)

DRIFT = [
    "eyes change colour",
    "scarf changes colour or loses its fray",
    "stripes move",
    "rain stops mid-scene",
    "daylight creeps in",
    "the lantern jumps brightness between scenes",
]

QUALITY_LIFT = (
    "amber key against blue rain in every frame; the lantern is the "
    "film's only moving light; shallow focus on Milo's eyes; one LUT and "
    "one grain pass at the very end, so the grade cannot drift"
)


def build_formula() -> str:
    """Assemble the whole formula from its locked parts."""
    lines = []
    lines.append("THE LANTERN LADDER -- Milo the Orange Cat and the Rain Lantern")
    lines.append("")
    lines.append(
        "ONE RULE: the lantern's light is the only thing that changes. "
        "It climbs 0% to 100% across 7 scenes: the story arc is a "
        "lighting arc.")
    lines.append("")
    lines.append(f"CAT (locked, paste verbatim): {CAT_LOCK}.")
    lines.append(f"SOUND (locked): {SOUND_LOCK}.")
    lines.append(f"LOOK (locked): {LOOK_LOCK}.")
    lines.append("")
    lines.append("TEMPLATE (copy, fill only the [brackets]):")
    lines.append("[LOOK] CAT [SHOT] [ACTION] [SETTING] [LIGHT: lantern at N%] SOUND")
    lines.append(f"Negative: {NEGATIVE}.")
    lines.append("")
    lines.append(
        "THE LADDER (4 s a scene, 12-frame dissolve; the last frame of "
        "scene N is the first frame of scene N+1):")
    for title, pct, shot, beat in LADDER:
        lines.append(f"{title} {pct}% [{shot}] -- {beat}")
    lines.append("")
    lines.append("FLOW:")
    lines.extend(FLOW)
    lines.append("")
    lines.append(f"SETTINGS: {SETTINGS}.")
    lines.append("")
    lines.append(
        "DRIFT CHECK -- fail the scene, never the lock, if: "
        + "; ".join(DRIFT) + ".")
    lines.append("")
    lines.append(f"QUALITY LIFT: {QUALITY_LIFT}.")
    return "\n".join(lines) + "\n"


def output_path() -> Path:
    """Where entry.txt goes: the grader's dir when set, else local."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output") / "entry.txt"
    return Path("output") / "entry.txt"


def main() -> None:
    text = build_formula()

    # The formula must stay complete and followable: every lock present,
    # all seven rungs present, tight enough to hand to a model.
    assert "CAT (locked" in text and CAT_LOCK in text
    assert "SOUND (locked" in text and SOUND_LOCK in text
    assert "LOOK (locked" in text and LOOK_LOCK in text
    assert "THE LADDER" in text and "DRIFT CHECK" in text
    assert "QUALITY LIFT" in text and "SETTINGS" in text
    assert len(LADDER) == 7
    assert all(f"{pct}%" in text for _, pct, _, _ in LADDER)
    assert all(shot in text for _, _, shot, _ in LADDER)
    assert 1500 <= len(text) <= 3000, f"formula is {len(text)} chars"

    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    written = out.read_text(encoding="utf-8")
    assert written == text, "entry.txt does not match the formula"
    print(f"wrote {out} ({len(text)} chars, verified)", file=sys.stderr)
    print(text, end="")


if __name__ == "__main__":
    main()
