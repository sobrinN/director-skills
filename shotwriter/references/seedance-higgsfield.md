# Seedance and Higgsfield Specifics

Platform notes for Seedance on Higgsfield (where Shotwriter's labeled-layer structure originated). Published Seedance tiers vary in max clip duration (from ~15s up to 30s on newer Higgsfield tiers); always read the active duration cap from the tool's UI.

## Contents
- [Higgsfield Elements](#higgsfield-elements)
- [Voice lock](#voice-lock)
- [Duration and long timelines](#duration-and-long-timelines)
- [Strengths worth writing confidently](#strengths-worth-writing-confidently)
- [Output settings](#output-settings)

---

## Higgsfield Elements

- Assets saved as Elements (e.g. `@char_hero`, `@loc_bathroom`, `@prop_product`) must match their saved names **letter for letter**. Every Element named in a pasted prompt attaches itself automatically; a misspelled name silently fails to attach.
- Images uploaded by hand alongside Elements are `@Image 1`, `@Image 2`... in upload order.
- With no named tags: `@image1…`, `@video1…`, `@audio1…` by load order.
- Every tag needs a role inside `CHARACTERS:` or `ENVIRONMENT:` (`assets-and-references.md`).

## Voice lock

Seedance locks a character's voice together with appearance in the character sheet. Reuse the same sheet reference across generations and the voice stays consistent. Describe the voice once inside `CHARACTERS:`, and only if the character has a spoken line; do not re-describe it in every prompt.

## Duration and long timelines

When the tool's duration cap allows long single generations (up to 30s), one take can carry an entire scene: a full emotional arc, a beat-cut music sequence, or an unbroken oner.

Use the canonical 8-section layout (`timing-and-continuity.md`):
1. `GENERAL STYLE:`, `CHARACTERS:`, `ENVIRONMENT:`, and `VISUAL LOOK:` at the top.
2. Timestamp-led shots (`SHOT 1: (0.0–2.17s) — ...`, `SHOT 2: (2.17–4.13s, HARD CUT at 2.17s) — ...`), each closing with `END STATE:` and paired directly with `PERFORMANCE:` on the next line.
3. `LOCKS:` and `SOUND:` at the bottom (`LOCKS:` holds continuity invariants, cut/FOV locks, physics, and closing exclusions across the full timeline).

## Strengths worth writing confidently

Write these directly instead of simplifying around them: true lens behavior (a fisheye warping the near hand before the face), mirror and floor reflections, lit crowds where extras act, one light source keeping its rhythm across every cut, the camera as a physical object (a phone set on a rock wobbles then locks; a drone catches lens droplets and wake shake), and long single takes carrying a full arc.

## Output settings

Words like `"8K"` set detail intent, not pixel dimensions; resolution and aspect ratio are set in the tool. Mention aspect in the prompt only when the tool has no aspect control.
