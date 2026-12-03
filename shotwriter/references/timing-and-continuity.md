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
| Single shot (oner) | one unbroken take, full emotional arc | `SHOT 1:` + `PERFORMANCE:` only, with `"One continuous shot, the camera does not cut on its own"` in `LOCKS:` |
| Sequential shots (no timecodes) | specific shots/cuts wanted, exact timing not | `SHOT 1:` + `PERFORMANCE:`, `SHOT 2: (HARD CUT) — ...` + `PERFORMANCE:` in order |
| Timed multishot | beats must land on a clock (music, product action, storyboard) | timestamped `SHOT 1: (0.0–X.Xs)` / `SHOT 2: (X.X–Y.Ys, HARD CUT at X.Xs)` + `PERFORMANCE:` |
| Freestyle b-roll | exploration, mood | `SHOT 1:` with no cut lock; let the generator find angles |

When cuts are specified at any level, lock in `LOCKS:` that the generator adds none: *"Cuts only at the stated points, the camera does not cut on its own."*

Terminology: **shots** are the segments (`SHOT 1`, `SHOT 2`, `SHOT 3`); **cuts** are the transitions between them (3 shots = 2 cuts).

Duration is the **generator's** cap, read from the tool. Plan the shot to use it, and split longer pieces into several generations, each sealed and chained.

## Canonical shot and stage formats

**Timed multishot (default whenever timing matters):**
```text
SHOT 1: (0.0–2.17s) — Diagonal wide from the vanity corner, eye-level, locked off, 63° FOV. [Opening position, action, and light/atmosphere interaction]. END STATE: [what the frame holds at 2.17s].
PERFORMANCE: [Character intention, physical attitude, and target-directed gaze for 0.0–2.17s].

SHOT 2: (2.17–4.13s, HARD CUT at 2.17s) — Mirror close-up, eye-level, locked off, 29° FOV. [Action and light/atmosphere interaction]. END STATE: [what the frame holds at 4.13s].
PERFORMANCE: [Character intention, physical attitude, and target-directed gaze for 2.17–4.13s].
```

**Sequential shots (cuts without timecodes):**
```text
SHOT 1: [Duration/shot size + angle + camera move + FOV — opening frame, action, light interaction, END STATE].
PERFORMANCE: [Character intention, physical attitude, and target-directed gaze].

SHOT 2: (HARD CUT) — [Duration/shot size + angle + camera move + FOV — action, light interaction, END STATE].
PERFORMANCE: [Character intention, physical attitude, and target-directed gaze].
```

**Single continuous shot (oner):**
```text
SHOT 1: (0.0–5.0s, one continuous shot) — [Shot size + angle + camera move + FOV — opening frame, action, light interaction, END STATE].
PERFORMANCE: [Character intention, physical attitude, and target-directed gaze].
```

Across internal cuts hold in `LOCKS:`: same character set, geometry, screen direction, gaze, light, wardrobe and prop state.

## Timed multishot stages

Use whenever one generation carries a whole scene: a storyboard with several shots, a product action, or a reveal.

- **`SHOT n:` leads, timestamp follows in parentheses**: `SHOT 1: (0.0–2.17s)` keeps the canonical label while giving the generator exact cut timestamps and letting you and the user discuss revisions (`"fix shot 4"`). Pair every `SHOT n:` directly with `PERFORMANCE:` on the next line.
- **Cross-references use timestamps only**: inside `LOCKS:` and `PERFORMANCE:` (when subdividing beats), refer to moments by timestamp (`"at 22.00s"`), never by shot number.
- **Contiguous math**: timed shots start at `0.0s`, never overlap or leave gaps, and the last `SHOT n:` ends exactly at the generation length.
- **`END STATE` for every shot**: close each `SHOT n:` with `END STATE:`—who is where, what changed, what stays the same. Generators drift exactly where the prompt stops giving instructions.
- **Physical processes as cause → effect, not results** (dramatic causality belongs to `sequencing`; this is how physical sequences read cleanly): ❌ `"the towel comes out white"` → ✅ `"he squeezes paste onto the towel → scrubs → drops it in the washer → presses START → HARD CUT → the door opens on a white towel."`
- **Storyboard to prompt**: carry a locked storyboard's angles, framing and shot order into `SHOT 1:`, `SHOT 2:`… one to one. The storyboard decides the shots; the prompt decides timing and action inside them.
- **Objects with a mechanism**: spell out the movement (cap, pump, button, hinge): `"flips the hinged cap open with his thumb, the cap stays attached"`.
- **Wrapping sections**: open with `GENERAL STYLE:`, `CHARACTERS:`, `ENVIRONMENT:`, and `VISUAL LOOK:`, put `SHOT 1:`/`PERFORMANCE:` … `SHOT n:`/`PERFORMANCE:` in the middle, and close with `LOCKS:` (3–6 concise continuity/physics/cut guardrails) and `SOUND:`.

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

- Carried state (wet/dry/bloodied), appearance, prop positions and one time of day persist; state them once in `LOCKS:` where they matter.
- Atmosphere that builds across shots rises in stated steps (`20% → 40% → 60%`).
- Eyelines and screen direction hold across cuts unless a cut deliberately crosses the line.

## Chaining generations

Each generation is sealed. To continue a scene:
1. End generation N's final `SHOT n:` with an `END STATE:`: positions, gaze, prop and wardrobe state, light, camera position.
2. Grab or generate the last frame; use it as the **start frame** of N+1 (image-to-video) when supported, or re-describe the identical state at the start of N+1's `SHOT 1:`.
3. N+1 describes its own action only; never mention `"the previous shot"`.
4. Plan a deliberate **empty-frame pause** (1–2 s of just the location) wherever takes will be stitched in the edit—it becomes a clean cut point.
5. Reuse the same identity references in `CHARACTERS:` and identical `LOCKS:` wording across generations.

`sequencing` decides *what* each `END STATE` must visibly carry for the story (its causal anchor); this file covers *how* it is written and handed to the next generation's `SHOT 1:`.
