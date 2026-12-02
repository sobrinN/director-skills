# Troubleshooting and Iteration

## Contents
- [Iteration protocol](#iteration-protocol)
- [Symptom to fix](#symptom-to-fix)

---

## Iteration protocol

1. **One change per attempt**, so you know what fixed it. Whatever already works is carried into the next attempt word for word.
2. Fix the **cause**, not the symptom: find the layer that governs it (identity → reference/locks, drift → missing END STATE, camera → OPTICS/CAMERA).
3. Fix a wrong detail inside a good take with a corrected frame, not a rewrite (`assets-and-references.md`).
4. Same defect across four batches → change the prompt or the source; more batching only burns credits.
5. Draft in a cheaper/shorter mode when the tool offers one, and spend full quality on the confirmed prompt.
6. Keep a note of the last working prompt; regress to it when an edit makes things worse.

## Symptom to fix

| Symptom | Likely cause | Fix |
| :--- | :--- | :--- |
| Character drifts or morphs across the clip | Long appearance text fighting the reference; no identity lock | Shorten character text, restate identity once in locks, reuse the same reference |
| Face changes at a cut | Cut not locked; references differ per shot | Same reference across shots; "same character, wardrobe, light across every cut" |
| Wrong prop appears in a shot | `@tag` used where the object is absent | Remove the tag from that shot |
| Forbidden thing keeps appearing | A negated word in the prompt | Rewrite as the target state ("stays upright" for "does not fall") |
| Subtitles or captions burn in | Quoted dialogue read as on-screen text | Name the speaker and delivery, add a closing "no subtitles or on-screen text" line, or turn captions off in the tool |
| Dialogue absent or garbled | Audio off, no named speaker, line too long | Enable audio; one speaker per line; shorten lines; name the language |
| Mouths don't match speech | Long or overlapping lines; noisy audio reference | Shorter lines, one speaker at a time, clean vocal reference |
| Camera ignores the move | Move stacked with others, or named by jargon | One move per shot; describe the visible effect |
| Static "photo" feel | Frame described, nothing moves | Add cause → effect action and subject motion in km/h or beats |
| Floaty, weightless motion | No mass or contact in the text | PHYSICS: inertia, contact, ground reaction, fabric and hair follow-through |
| Dead, glassy faces | Acting stated as emotion or facial choreography | `acting` skill: tactic on a visible target |
| Unwanted extra cuts | Cuts unlocked | "cuts only at the specified points, the camera does not cut on its own" |
| Whip reads as a hard cut | Whip shorter than ~0.8 s | Lengthen the whip window |
| Fog/light inconsistent across shots | Mood words, no numbers | Fog % and Kelvin per shot, built in steps |
| Last seconds drift or invent action | Prompt stops giving instructions | Add an END STATE to every stage |
| Logo, brand name or text appears | Camera/film/brand name in prompt, or small text unstated | Remove brand names; state critical text in words |
| Crack/break looks like a bullet hit | Impact point implied | Anti-impact lock (`camera-and-light.md`) |
| Everything looks generic "cinematic" | Style words instead of visible evidence | Light source and direction, lens behavior, material-based color |
| Prompt works for one generator, fails on another | Wrapper or capability mismatch | `generator-adaptation.md` |
