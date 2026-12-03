# Troubleshooting and Iteration

## Contents
- [Iteration protocol](#iteration-protocol)
- [Symptom to fix](#symptom-to-fix)

---

## Iteration protocol

1. **One change per attempt**, so you know what fixed it. Whatever already works is carried into the next attempt word for word.
2. Fix the **cause**, not the symptom: find the section that governs it (identity → `CHARACTERS:`/`LOCKS:`, drift → missing `END STATE:` in `SHOT n:`, camera → `SHOT n:`, light/grain/contrast → `VISUAL LOOK:`, acting → `PERFORMANCE:`, audio → `SOUND:`).
3. Fix a wrong detail inside a good take with a corrected frame, not a rewrite (`assets-and-references.md`).
4. Same defect across four batches → change the prompt or the source; more batching only burns credits.
5. Draft in a cheaper/shorter mode when the tool offers one, and spend full quality on the confirmed prompt.
6. Keep a note of the last working prompt; regress to it when an edit makes things worse.

## Symptom to fix

| Symptom | Likely cause | Fix |
| :--- | :--- | :--- |
| Character drifts or morphs across the clip | Long appearance text fighting the reference; no identity lock | Shorten text in `CHARACTERS:`, restate identity once in `LOCKS:`, reuse the same reference |
| Face changes at a cut | Cut not locked; references differ per shot | Same reference across shots; `"same character, wardrobe, light across every cut"` in `LOCKS:` |
| Character looks older / weathered skin than reference | Missing apparent age in `CHARACTERS:`; feature callouts (`hairline`, `beard`) or `"unretouched skin texture"` + grain/contrast etching lines on faces; character enters far away in low light before a close-up | State apparent age in `CHARACTERS:` (`in his early 30s` or user age) + `smooth healthy skin`; drop `hairline` and `"unretouched skin texture"`; keep grain fine/shadow-only with soft eye-level front fill on close-ups |
| Wrong prop appears in a shot | `@tag` used inside `SHOT n:` where the object is absent | Remove the tag from that `SHOT n:` |
| Forbidden thing keeps appearing | A negated word in the prompt | Rewrite as the target state (`"stays upright"` for `"does not fall"`) |
| Subtitles or captions burn in | Quoted dialogue read as on-screen text | Name speaker and delivery in `SOUND:`, add `"no subtitles, no on-screen text"` in `LOCKS:`, or turn captions off in the tool |
| Dialogue absent or garbled | Audio off, no named speaker, line too long | Enable audio; one speaker per line in `SOUND:`; shorten lines; name the language |
| Mouths don't match speech | Long or overlapping lines; noisy audio reference | Shorter lines, one speaker at a time in `SOUND:`, clean vocal reference |
| Camera ignores the move | Move stacked with others, or named by jargon | One move per `SHOT n:`; describe the visible effect |
| Static "photo" feel | Frame described, nothing moves | Add cause → effect action and subject motion in `km/h` or beats inside `SHOT n:` |
| Floaty, weightless motion | No mass or contact in the text | State physical interaction in `SHOT n:` and inertia, contact shadows, and ground reaction in `LOCKS:` |
| Dead, glassy faces | Acting stated as emotion or facial choreography | `acting` skill compiled into `PERFORMANCE:`: tactic on a visible target + physical attitude |
| Unwanted extra cuts | Cuts unlocked | `"cuts only at the stated points, the camera does not cut on its own"` in `LOCKS:` |
| Whip reads as a hard cut | Whip shorter than ~0.8 s | Lengthen the whip window |
| Fog/light inconsistent across shots | Mood words, no numbers | Fog % in `ENVIRONMENT:` and Kelvin in `VISUAL LOOK:`, built in steps |
| Last seconds drift or invent action | Prompt stops giving instructions | Add an `END STATE:` to every `SHOT n:` |
| Logo, brand name or text appears | Camera/lens/director name in prompt, or small text unstated | Remove camera/lens/director names (film stock look names belong only in `VISUAL LOOK:`); state critical text in words |
| Crack/break looks like a bullet hit | Impact point implied | Anti-impact lock in `LOCKS:` (`camera-and-light.md`) |
| Everything looks generic "cinematic" | Style words without visible evidence | Pair `GENERAL STYLE:` with light source/direction/Kelvin + stock/grain in `VISUAL LOOK:`, lens behavior in `SHOT n:`, and material-based color |
| Prompt works for one generator, fails on another | Internal syntax or capability mismatch | `generator-adaptation.md` |
