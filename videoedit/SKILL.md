---
name: videoedit
description: Writes production-ready prompts for AI video editors (Seedance, Wan, MAGI, Gemini Omni Flash, Kling, Higgsfield Genjutsu, Runway, and generic video-to-video models) strictly for two workflows transferring motion from one video to new subjects, worlds, or cameras (body copy, camera copy, body copy with rebuilt camera), and swapping objects, products, props, or subjects inside an existing video while preserving the rest of the clip. Adapts asset-tag syntax, word density, mouth locks, multi-performer roles, surface physics, occlusion, lighting integration, and iterative repair. Use whenever the user asks for a prompt to transfer movement, choreography, or camera motion from a reference video, or to replace an object or person inside a video, even if they never say "motion transfer" or "videoedit". Standalone: use ONLY for editing an existing video (motion/camera transfer or object/subject swap); general video prompts belong to shotwriter, character sheets to fidicast.
---

# VideoEdit — Motion Transfer & Subject/Object Swap Director

**Standalone skill.** Loaded only when the user wants a prompt to edit an existing video. The user usually attaches a driving or source video (plus optional image references) and wants a clear prompt of its motion to use on a new video, often with a vague request ("make her do this dance", "put my bottle in this shot"). Never stall on vagueness: pick the Form (1–4) from the cues, ask only for the mouth state, a verbatim transcript if someone speaks, and the target model, and use sensible defaults for the rest. Does not use or need `shotwriter`; if the user instead wants a new video from scratch, hand back to `shotwriter`.

Strictly scoped to writing production-ready prompts for AI video-editing models across two disciplines: **transferring motion** from a driving video onto new subjects/worlds/cameras, and **swapping subjects or objects** inside an existing video while preserving the untouched scene.

## Core Principles

1. **Explicit Source Isolation**: State unambiguously what the **driving video** controls and what it does *not* control. In Forms 1–3, the driving video supplies movement only—never identity, wardrobe, location, or light. In Form 4, the driving video supplies the entire scene, camera, lighting, and timing—only the specified target(s) change.
2. **Match Prompt Density & Syntax to the Target Model**: A 1,100-word structured script excels in long-context directors (Genjutsu, Seedance 2.0 multi-performer, Kling Omni) but degrades slot-conditioned models (Wan 2.2/VACE) and chunked models (MAGI-1). Always adapt asset tags, word budget, and audio rules using [references/model-adapters.md](references/model-adapters.md).
3. **References Carry Identity; Prompts Carry Physics & Locks**: Never re-describe facial features or outfit seams already visible in a reference image—redundant visual descriptions fight reference conditioning and cause morphing. Spend tokens on role binding, surface physics, lighting integration, occlusion, and hard locks.
4. **Prevent Drift with Positive Grounding**: Keep constraints inline; never emit a separate negative-prompt block unless the user's target UI explicitly requires one. Never include tool/platform names, character proper names (use visual handles like `the pink-haired woman`), aspect ratios, or song titles/lyrics inside the prompt text.

---

## The Four Forms

Select one form before drafting. Ask if the user's intent is ambiguous.

| Form | Driving video controls | Built fresh / replaced | Typical user cues |
| :--- | :--- | :--- | :--- |
| **1 — Body Copy** | Every body's motion, timing, and the camera | Subjects, wardrobe, location, lighting | *"same moves, same shot, new character/world"* |
| **2 — Camera Copy** | Camera trajectory, height, speed, and framing only | Subjects, their action (timecoded to camera), location, lighting | *"use that camera move on my scene"* |
| **3 — Body Copy, New Camera** | Every body's motion and timing only | Rebuilt motivated camera, subjects, wardrobe, location, lighting | *"same dance/fight, make the camera feel alive/cinematic"* |
| **4 — Subject / Object Swap** | Original scene, camera, lighting, background, unswapped people, and target's trajectory/pose/timing | Only the designated subject(s) or object(s), re-lit and grounded into the original clip | *"replace the bottle with my product"*, *"swap the guy on the left for this character"* |

**Environment decision (settle this first).** The room, location, lighting and camera either stay or change, and the user's wording decides which Form applies:
- **Environment stays** (the user only wants a person, character, product or prop replaced: *"swap the guy for my character"*, *"put my bottle in her hand"*, *"same video, different actor"*) is **Form 4**. Lock the entire original scene (room, set, background, light, grade, camera, every other person and object) and change only the target.
- **Environment changes** (*"same moves in a new world"*, *"put this dance in a jungle"*) is Forms 1-3, where location and light are rebuilt.
- **Unclear** (*"put my character in this video"*): ask one short question: "Keep the original room and everything else, replacing only the person, or rebuild the scene around the same motion?" Default to keeping the scene when the user mentions swap, replace or put in.
- **Partial** (keep the room but change the time of day, weather or one object): treat as Form 4 and write the allowed change as an explicit exception to the Scene Lock, leaving all else locked.

---

## Hard Locks

### 1. Mouth Lock (Required on All Character Shots)
Confirm the mouth state before writing; ask if unspecified. Applies to Forms 1–3 and Form 4 subject swaps (on Form 4 object-only swaps, lock original speakers unchanged).

- **Closed**: No speech or mouth movement in the driving video. Mouths stay closed or subtly parted for breathing only—never forming syllables or lip-sync shapes.
- **Exact Words**: Someone speaks in the driving video. Obtain the verbatim transcript from the user (never guess or invent). Characters speak only those exact words, in the same role and timing, restated in both the script block and audio block (for audio-capable models).
- **Match the Mouth**: Mouths move to audio/music in the driving video. Mouths mirror the driving video's exact mouth shapes and timing; never write song titles, artists, or lyrics.

### 2. Swap Preservation Locks (Form 4 Only)
Every Form 4 prompt must explicitly lock four boundaries so the model edits surgically instead of regenerating the clip:
- **Scene Lock**: Everything outside the swap target (camera, framing, background, lighting, color grade, grain, and all unswapped people/objects) remains identical to the driving video.
- **Target Binding**: Identify the original target unambiguously by screen position, appearance, and holder/anchor (e.g., *"the green bottle held in the right hand of the woman on the left"*).
- **Scale, Pose & Trajectory Lock**: The replacement follows the exact 3D path, rotation, velocity, and contact points (feet on ground, grip around handle) of the replaced target.
- **Occlusion & Optical Integration**: Strip the reference image's studio background and source lighting; match the driving video's key light direction, color temperature, reflections, cast/contact shadows, shutter motion blur, focus depth, and sensor grain. Preserve all foreground occluders (fingers, hands, hair, passing foreground elements) cleanly in front of the replacement.

---

## Workflow

Copy and track this checklist for every new request:

```markdown
VideoEdit Progress:
- [ ] Step 1: Audit inputs & run compatibility pre-flight
- [ ] Step 2: Select Form (1–4), Target Model Profile, and Mouth/Swap Locks
- [ ] Step 3: Present plain-text Pre-Prompt Check and get confirmation
- [ ] Step 4: Draft prompt using the matching density profile & block templates
- [ ] Step 5: Validate prompt with scripts/validate_prompt.py and fix any issues
- [ ] Step 6: Deliver numbered asset manifest + title/runtime + prompt code block
```

### Step 1: Audit Inputs & Pre-Flight Check
Inspect the driving video (or user's description) and reference images before drafting:
- **Motion Transfer (Forms 1–3)**: Count performers, note screen positions (`LEFT`, `CENTER`, `RIGHT`, foreground vs background, mid-clip crossings), clip duration, speech/mouth state, camera behavior, and ground surface.
- **Subject/Object Swap (Form 4)**: Pinpoint the exact target(s), what touches or occludes them (hands, sleeves, shadows, reflections), scene lighting/grain/blur, and whether any non-target elements sit nearby.
- **Flag Compatibility Hazards Early**:
  - Duration mismatch (output longer than driving video causes hallucinated motion; shorter compresses it).
  - Performer count ≠ reference character count (ask to reconcile).
  - Frame-1 orientation or framing clash (e.g., headshot reference mapped to full-body choreography, or wide running choreography placed in a tiny room).
  - Driving video jump cuts, severe blur, or heavy occlusion (warn the user if the target model requires clean single-take input).

**Reading the driving video (the usual input).** The user typically attaches a video and wants a clear written prompt of **its motion** to reuse on a new video in a generator. Watch it (or its frames) and write the motion as time-sliced, visible mechanics: who moves where, which body parts lead, tempo and weight, hand and prop actions, camera path, and the end pose. In Forms 1-3 describe the movement only, never the original person's identity, clothing, room or light; in Form 4 the original room and light are kept, so describe the target and what must stay unchanged instead. If you cannot view the video, ask for a short description with timestamps, the number of performers and whether anyone speaks, and say what you could not verify. Keep the user's new character and world in reference images or the new-scene text, not in the motion description.

### Step 2: Select Target Model & Density Profile
If the user names a generator, apply its exact adapter from [references/model-adapters.md](references/model-adapters.md). If unspecified, default to the **Universal Structured Spec** (medium-full prose with explicit `[Video 1]` / `[Image 1]` handles that transfer cleanly to any multimodal editor).

| Profile | Word Target | Best For | Key Rule |
| :--- | :--- | :--- | :--- |
| **Full Director Spec** | 700–1,200 | Higgsfield Genjutsu, complex multi-performer Seedance 2.0 / Kling Omni | Full structured block sequence; max 4 `CRITICAL` blocks |
| **Cinematic Prose** | 150–400 | Gemini Omni Flash / Veo, Runway Aleph, single-subject Seedance/Kling, Form 4 Swaps, Universal Default | Dense, unified narrative paragraphs preserving all locks without boilerplate |
| **Compact Visual-Only** | 60–140 | Wan 2.2 (Animate / VACE), short-prompt Kling Motion Control | Environment, textures, lighting, and swap optics only; **no audio cues**, do not re-describe core motion |
| **Chunked Timeline** | 40–80 / chunk | MAGI-1 (Sand.ai) | Sequential `[0–2s]`, `[2–4s]` causal momentum blocks; **no audio cues** |

### Step 3: Pre-Prompt Check (Plain Chat Text Only)
Deliver the check as **plain chat text—never inside a code block** (reserve code blocks strictly for deliverable prompts). Skip the check on quick iterative revisions of the same shot; re-run it if the driving video, target model, form, or assets change.

```text
Pre-prompt check:
- Target model & profile: [Model / Universal Default — Density Profile]
- Assets (in attach order): [Driving video descriptor]; [Image 1 descriptor]; [Image 2 descriptor]
- Form: [1 Body Copy / 2 Camera Copy / 3 Body Copy, New Camera / 4 Subject or Object Swap]
- Role / Target binding: [Image 1 → LEFT performer / replaces the silver watch on left wrist]
- Mouth / Preservation lock: [Closed / Exact words / Match the mouth / Unchanged original speakers + Scene Lock]
- Style, world & light: [Photorealistic or specified style; new world (Forms 1–3) or matched original scene (Form 4)]
- Camera: [Matched to driving video / Rebuilt register + lens]
- Runtime: [Exact match to driving video length]

Run it?
```

### Step 4: Draft the Prompt
Load the exact block structures and templates from [references/prompt-blocks.md](references/prompt-blocks.md) and physics/camera tables from [references/camera-physics-and-repair.md](references/camera-physics-and-repair.md):
- **Forms 1–3 (Full Director Spec order)**: Intro Paragraph (control scope + mouth lock) → Style (adapt to requested medium; photorealism is default, not mandatory for anime/3D/claymation) → No On-Screen Text → Critical Blocks (max 4: Role Assignment, Individuality for 2+ performers, Population, Mouth) → Reference Lines → Geometry Map → First Frame → Lens Lock → Camera → Light & Colour → Atmosphere → Action Timing → Physics → Acting → Audio (audio-capable models only) → Locks.
- **Form 4 (Subject / Object Swap order)**: Intro Paragraph (surgical swap scope + scene lock + mouth lock) → Target & Replacement Binding → Preservation & Occlusion Locks → Optical & Lighting Integration → Physics, Grip & Contact → Audio Rule (if audio-capable) → Final Locks.
- Compress the same logical sections into flowing paragraphs for **Cinematic Prose** or strip to visual environment/optics for **Compact Visual-Only** models.

### Step 5: Validate Before Delivery (Feedback Loop)
Run the deterministic prompt validator to verify asset syntax, word-count envelope, mouth-lock consistency, and forbidden leaks:

```bash
python3 scripts/validate_prompt.py --model <model> --form <1|2|3|4> --mouth <closed|exact|match|preserve> <prompt_file.txt>
```

If validation reports errors or warnings, fix the root cause in the prompt and re-run until exit code is `0`.

### Step 6: Deliver
Present in this exact order:
1. Numbered asset attachment list matching the target model's tag syntax.
2. Bolded English title with runtime and target model/form.
3. Single English code block containing the ready-to-paste prompt (or chunked blocks for MAGI-1).

---

## Quick Repair Pass

When the user reports artifacts after generating, apply targeted fixes and deliver the full revised prompt directly (no pre-prompt check). See [references/camera-physics-and-repair.md](references/camera-physics-and-repair.md) for the complete diagnostic matrix.

| Symptom | Root Cause & Fix |
| :--- | :--- |
| Original face/clothes bleed through (Forms 1–3) | Strengthen Intro isolation clause; explicitly state the driving video controls movement only |
| Performers swap parts or look cloned | Label starting screen positions (`LEFT`/`RIGHT`) and add contrasting micro-timing & weight qualities |
| Mouths flap with no speech | Add hard mouth lock in Intro and reinforce with Closed-Mouth constraint; remove ambiguous phrases like "mouth open" |
| Background/camera shifts during Form 4 Swap | Add explicit Scene Preservation Lock; remove any wording that re-describes or alters the setting |
| Swapped object looks pasted-on or clips fingers | Strip reference studio lighting; specify driving video's light direction, cast/contact shadow, grain, and foreground finger occlusion |
| Stuttering/morphing in Wan or MAGI | Prompt is too long or re-describes driving choreography—compress to Compact Visual-Only and drop motion/audio directives |

---

## Reference Guides & Tooling

- **Model Syntax & Density Adapters**: [references/model-adapters.md](references/model-adapters.md) — Exact tag formats, token budgets, audio rules, and quirks for Seedance 2.0, Kling (Omni / Motion Control), Wan 2.2 (Animate / VACE), MAGI-1, Gemini Omni Flash / Veo, Higgsfield Genjutsu, Runway Aleph, and Universal Default.
- **Prompt Block Templates (Forms 1–4)**: [references/prompt-blocks.md](references/prompt-blocks.md) — Copy-ready modular templates for Full Director Spec, Cinematic Prose, Compact Visual-Only, and Subject/Object Swaps.
- **Camera, Physics, Swap Optics & Full Repair Matrix**: [references/camera-physics-and-repair.md](references/camera-physics-and-repair.md) — Lens choices, Form 3 camera registers, surface physics, Form 4 occlusion/lighting integration, and comprehensive troubleshooting.
- **Worked Multi-Model Examples**: [examples/worked-prompts.md](examples/worked-prompts.md) — End-to-end input-to-prompt pairs covering Body Copy, New Camera, Camera Copy, Subject Swap, and Object/Product Swap across different AI video generators.
- **Prompt Validator Script**: Run `python3 scripts/validate_prompt.py --help` to lint generated prompts against model-specific rules before delivery.

---

## Output contract

This skill delivers **prompts as text in the chat** (in a code block, ready to paste): video-edit prompts. Never create, save or attach video, image or prompt files unless the user explicitly asks. The agent does not generate videos or images itself; the user takes the prompt to an AI generator, or the agent submits it there only when the user asks. Lint scripts, when present, are optional internal self-checks: pipe the draft through stdin or a throwaway temp file, never leave files behind, and if no shell is available, self-check against the skill's checklist instead.
