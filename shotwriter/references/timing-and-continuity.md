# Timing and Continuity

## Contents
- [Choosing timing precision](#choosing-timing-precision)
- [Canonical shot and stage formats](#canonical-shot-and-stage-formats)
- [Timed multishot stages](#timed-multishot-stages)
- [Cut types and cut locks](#cut-types-and-cut-locks)
- [Whip pans and speed modes](#whip-pans-and-speed-modes)
- [Continuity inside a generation](#continuity-inside-a-generation)
- [Chaining generations](#chaining-generations)

---

## Choosing timing precision

These are points on a scale, not a binary. Pick the least precision the shot needs.

| Level | When | How |
| :--- | :--- | :--- |
| Single shot (oner) | one unbroken take, full emotional arc | `"One continuous shot, the camera does not cut on its own."` |
| Sequential shots (no timecodes) | specific shots/cuts wanted, exact timing not | `SHOT 1 — … HARD CUT … SHOT 2 — …` in order |
| Timed multishot | beats must land on a clock (music, product action, storyboard) | timestamp-led stages + explicit `HARD CUT`s at stated seconds |
| Freestyle b-roll | exploration, mood | no cut lock; let the generator find angles |

When cuts are specified at any level, lock that the generator adds none: *"Cuts only at the stated points, the camera does not cut on its own."*

Terminology: **shots** are the segments (`SHOT 1`, `SHOT 2`, `SHOT 3`); **cuts** are the transitions between them (3 shots = 2 cuts).

Duration is the **generator's** cap, read from the tool. Plan the shot to use it, and split longer pieces into several generations, each sealed and chained.

## Canonical shot and stage formats

**Timed multishot (default whenever timing matters):**
```text
0.0–2.17s — SHOT 1 — DIAGONAL WIDE FROM THE VANITY CORNER, 63° FOV:
[Camera + action inside the stage]
END STATE: [what the frame holds at 2.17s]

2.17s HARD CUT

2.17–4.13s — SHOT 2 — MIRROR CLOSE-UP, 29° FOV:
[Camera + action inside the stage]
END STATE: [what the frame holds at 4.13s]
```

**Sequential shots (cuts without timecodes):**
```text
SHOT 1 — [framing + action + END STATE]
HARD CUT
SHOT 2 — [framing + action + END STATE]
```

Across internal cuts hold: same character set, geometry, screen direction, gaze, light, wardrobe and prop state.

## Timed multishot stages

Use whenever one generation carries a whole scene: a storyboard with several shots, a product action, or a reveal.

- **Timestamp leads, shot label follows**: timestamps tell the generator when the cut lands; `SHOT n` lets you and the user discuss revisions (`"fix shot 4"`). Keep both.
- **Cross-references use timestamps only**: inside rules, locks, and `ACTING TASK` blocks, refer to moments by timestamp (`"at 22.00s"`), never by shot number.
- **Contiguous math**: stages start at `0.0s`, never overlap or leave gaps, and the last stage ends exactly at the generation length.
- **`END STATE` for every stage**: close each stage with what the frame holds at its last second—who is where, what changed, what stays the same. Generators drift exactly where the prompt stops giving instructions.
- **Physical processes as cause → effect, not results** (dramatic causality belongs to `sequencing`; this is how physical sequences read cleanly): ❌ `"the towel comes out white"` → ✅ `"he squeezes paste onto the towel → scrubs → drops it in the washer → presses START → time cut → the door opens on a white towel."`
- **Storyboard to prompt**: carry a locked storyboard's angles, framing and shot order into the stage headings one to one. The storyboard decides the shots; the prompt decides timing and action inside them.
- **Objects with a mechanism**: spell out the movement (cap, pump, button, hinge): `"flips the hinged cap open with his thumb, the cap stays attached"`.
- **Wrapping layers**: open with `SCENE CONTEXT` and `ACTIVE REFERENCES` (see `assets-and-references.md`), place `ACTING TASK` blocks above the timeline, and close with `POSITIVE LOCKS` (3–6 short invariant lines; on Seedance/Higgsfield you may label this `HOLD FOR THE FULL TIMELINE` if the user prefers that wording).

## Cut types and cut locks

`HARD CUT`, `SMASH CUT`, `MATCH CUT`, `INSERT CUT`, `REVERSE CUT`, `WHIP CUT`. Fades and crossfades only when explicitly requested.

Two states of one object (a towel dirty vs. clean, a car dry vs. wet) take two references and an exact replacement moment, always **across a cut, never on screen**.

## Whip pans and speed modes

**Whip-pan timing:**
```text
0.0–0.3s — Subject A settled
0.3–1.1s — WHIP motion-blur transition (0.8s)
1.1–1.4s — Subject B settled
```
A whip shorter than ~0.8 s tends to render as a hard cut without blur.

**Mixed time-speed (real-time + slow-mo):** hard cuts only between speed modes; each shot is one speed start to finish.

## Continuity inside a generation

- Carried state (wet/dry/bloodied), appearance, prop positions and one time of day persist; state them once in `POSITIVE LOCKS` where they matter.
- Atmosphere that builds across shots rises in stated steps (`20% → 40% → 60%`).
- Eyelines and screen direction hold across cuts unless a cut deliberately crosses the line.

## Chaining generations

Each generation is sealed. To continue a scene:
1. End generation N with an `END STATE`: positions, gaze, prop and wardrobe state, light, camera position.
2. Grab or generate the last frame; use it as the **start frame** of N+1 (image-to-video) when supported, or re-describe the identical state in N+1's `FIRST FRAME`.
3. N+1 describes its own action only; never mention `"the previous shot"`.
4. Plan a deliberate **empty-frame pause** (1–2 s of just the location) wherever takes will be stitched in the edit—it becomes a clean cut point.
5. Reuse the same identity references and identical lock wording across generations.

`sequencing` decides *what* each `END STATE` must visibly carry for the story (its causal anchor); this file covers *how* it is written and handed to the next `FIRST FRAME`.
