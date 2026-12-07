#!/usr/bin/env python3
"""LOCKSTEP: the best AI video formula for animation.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic,
offline, no wall-clock reads: the same bytes on every run.
"""

import os
import sys

FORMULA = """THE LOCKSTEP FORMULA - Best AI Video Formula for Animation
Lock character, sound and quality in that order. One repeatable
recipe, any tool, any character.

THE FORMULA IN ONE LINE
Character Bible (locked once) + Shot Prompt (4 parts) + Sound Bed
(built first) + 5-Shot Pass + 5-Point Gate = a clip that still
looks like the same character on shot 20.

STEP 1 - LOCK THE CHARACTER (do once, never re-prompt)
Write a Character Bible of 8 frozen fields: name; silhouette
(one shape, e.g. round body, long ears); 3 palette hexes; face
reference image; outfit; proportions (head:body, e.g. 1:2);
voice ID; motion signature (e.g. hops, never walks). Freeze it.
Every later prompt pastes the Bible verbatim - never describe
the character from memory again. One change = a new Bible
version, never a silent edit.

STEP 2 - THE 4-PART SHOT PROMPT
Every shot prompt = [Character lock] + [Action, one verb] +
[Camera, one move] + [Style lock]. Example: "Pip the fox
(Character Bible v1: round body, long ears, #E86A33 / #FFF3E0 /
#2B2B2B) hops over a puddle, static medium shot, flat 2D cel
animation, 24fps." Ratio: 40% of the prompt is the character
lock, 60% is the shot. One action per shot, one camera move per
shot - two verbs is how characters melt.

STEP 3 - SOUND FIRST, VIDEO SECOND
Build the sound bed before generating a single frame: 3 layers,
fixed mix - dialogue 60%, sound effects 25%, music 15% (music
at -18 dB under dialogue). Record or generate the voice first,
cut the video to the waveform, and time every cut to a sound,
never to a guess.

STEP 4 - THE 5-SHOT PASS (settings that do not move)
Generate in passes, same settings every time: 24fps, 1280x720,
shots of 5 seconds max, seed locked (e.g. seed 42), same
reference image every shot. Pass 1: keyframes only. Pass 2:
motion. Pass 3: upscale. Change at most ONE variable per
regeneration - change the seed and the prompt together and you
will never know what fixed it.

STEP 5 - THE 5-POINT QUALITY GATE (ship nothing that fails)
Score every shot 0/1 on: (1) face matches the Bible, (2) palette
stays inside the 3 hexes, (3) lips match the voice, (4) audio mix
holds 60/25/15, (5) cut lands on motion or sound. Ship only
shots scoring 5/5; reshoot any shot at 3 or below; a shot that
fails (1) is dead - never patch it, regenerate it. If two shots
in a row fail the same point, fix the Bible, not the prompt.

WORKED EXAMPLE - "Pip crosses the puddle", 10 seconds, 2 shots
Bible v1 as above. Shot 1 (0-5s): the prompt from Step 2, seed
42. Shot 2 (5-10s): "Pip shakes water off, close-up on face,
same Bible, same seed." Sound: Pip's line "Cold! Cold! Cold!"
(60%), splash SFX (25%), plucky music bed (15%). Gate: shot 1
scored 5/5; shot 2 scored 4/5 (lips off by 2 frames) - nudged
the voice 2 frames earlier, rescored 5/5. Total: 40 minutes,
2 generations, 0 character drift.

WHY IT WORKS
Character drift, silent-first editing and unmeasured quality are
the three ways AI animation fails. LOCKSTEP removes all three
with one frozen Bible, one sound-first order and one scored
gate - repeat it shot after shot and the 20th shot still looks
like the 1st.

DIAGNOSIS TABLE - when a clip looks wrong, fix the step named
Face changed between shots -> Step 1: the Bible was paraphrased.
Voice and lips drift apart -> Step 3: video cut before the voice
existed. Colours wander -> Step 5 point (2): palette unchecked.
Motion looks floaty -> Step 4: more than one variable changed.
Clip feels cheap, nothing visibly wrong -> Step 3: music added
after the edit instead of before it.

TIME BUDGET - spend the minutes where they pay
Bible 20%, prompts 10%, sound bed 25%, generation 25%, gate and
reshoot 20%. A Bible written in 8 minutes saves 8 regenerations;
a gate skipped to save 5 minutes costs a whole clip.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
