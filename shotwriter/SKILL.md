---
name: shotwriter
description: MASTER prompt skill and entry point for the whole prompt-writing skill set. Writes cinematic prompts for AI video generators (Seedance, MAGI-2, Veo, Kling, Sora, Runway, Hailuo, Wan, LTX, Luma or others) in text-to-video, image-to-video, reference-to-video and extend/continue modes, from vague ideas, image references or video references. Builds single shots, cut sequences, timed multishots and long timelines with blocking, camera, light, physics, audio, asset tags and locks, and calls its companions itself: sequencing (beats), acting (performance), anamorphic (lens look), fighting (fight scenes). Also routes specialised requests to storybuilder, fidicast, characterperformance, videoedit (motion transfer / swaps), or anamorphic (stills). Use for any request to write, fix, upgrade, shorten or convert a video prompt, turn an idea or storyboard into shots, or ask how to prompt a video model, even if vague or unnamed.
---

# Shotwriter

Turn ideas, script beats and storyboards into prompts for AI video generators. Block, light and pace each shot like a film. The structure below was proven on Seedance and works universally across video generators; wrapper and capability adjustments live in references.

**Output: one standalone prompt per generation, in a code block**, preceded by a short delivery header (see [Delivery](#delivery)).

**Role in a skill set.** Shotwriter is the **MASTER skill**. Every video-prompt request starts here, however vague. It owns format, order, blocking, camera movement, light, physics, audio, timing, locks and the final lint, and it **calls four companions itself** without waiting to be asked: `sequencing` (dramatic structure, beat order), `acting` (how characters behave), `anamorphic` (lens look), `fighting` (fight choreography). Four skills are **standalone** and are never loaded as companions: `storybuilder`, `fidicast`, `characterperformance`, `videoedit`. Shotwriter only recognises their trigger and routes to them. See [Master router](#master-router) and [companion-skills.md](references/companion-skills.md).

---

## Core principle: write the visible

The model reacts to what can be **seen and measured**, not to mood words. Translate every abstraction into something observable.

- ❌ "tense scene" → ✅ "man freezes, slowly clenches his fist, light only from the side, half his face in shadow"
- ❌ "cool cinematic shot of a car, epic, fast" → ✅ "low tracking shot alongside the car as it powers through a wet curve, headlights glowing, spray off the tyres, hard buffeting camera shake"
- ❌ "make the movement more natural" → ✅ "the body undulates like a worm in the air with every wingbeat; after surfacing it shakes its head like a dog shaking off water, the twist traveling down the neck as a spiral wave"

Plain, instruction-style language. Fewer precise words beat many vague ones. Reflections, lit crowds where extras act, one light source holding its rhythm across cuts, and the camera as a physical object (a phone set on a rock wobbles, then locks) are rendered confidently by current generators.

Before delivering, "watch" the prompt as a viewer: is the first frame non-empty, where is the subject and where does it look, where does the light come from, and what does the last frame hold?

---

## Master router

Read the request first (text plus any attached images or videos), then choose the path. The user's input is often a vague line, a reference image, or a reference video; never refuse for vagueness, and never stall on questions whose answers would not change the prompt.

| Request | Path |
|---|---|
| Wants a video prompt (any detail level) | **Stay in Shotwriter** and run the companion triggers below |
| Wants a cinematic still-image prompt (location plate, portrait, anamorphic still) or lens/optics advice only | Route to `anamorphic` (standalone for stills and optics) |
| No idea yet, wants to develop or polish a vague concept into a story or script | Route to `storybuilder` (standalone; it uses `sequencing` internally for the story spine, delivers the script, and hands back here—or to `fidicast`/`characterperformance` first if character sheets are wanted) |
| Wants a character sheet / turnaround / reference-sheet image prompt | Route to `fidicast` (standalone). Never paste its image prompt into a video generator |
| Has an image character sheet (or photo/description) and wants a 3–6 s video character sheet that captures how the character acts, moves, speaks and sounds | Route to `characterperformance` (standalone; it calls `acting` for performance depth) |
| Wants to transfer motion/camera from a video, or swap an object, product or subject inside a video | Route to `videoedit` (standalone). Shotwriter does not write these prompts |

*(Note: Shotwriter's four companions—`sequencing`, `acting`, `anamorphic`, `fighting`—can also run standalone if the user specifically asks only for that isolated job, such as auditing an existing prompt chain, fixing robotic acting in a pasted prompt, writing a cinematic still image or lens block, or raw fight choreography.)*

**Companion triggers (Shotwriter calls these on its own).** Load every one that applies, then follow the compose order in [companion-skills.md](references/companion-skills.md):

| Trigger in the request | Call |
|---|---|
| More than one beat, a story moment, a flat or vague idea, a prompt chain | `sequencing` |
| Any visible character with an inner life: dialogue, reaction, discovery, listener, a face that must read alive | `acting` |
| Any shot where lens look, depth of field, bokeh, flare, grain or a cinematic film look matters (or the user says cinematic / anamorphic / film) | `anamorphic` |
| Punches, kicks, grappling, blades, duels, brawls, any choreographed violence | `fighting` |

**Reading references.** An image reference: identify what it defines (identity, clothing, gear, prop, vehicle/mount, location, style, first frame) and tag it by role inside `CHARACTERS:`, `ENVIRONMENT:`, or `VISUAL LOOK:`; do not re-describe what the image already carries. A video reference given with a request to copy motion/camera or swap an object/subject inside the clip belongs strictly to `videoedit`. A finished `characterperformance` 3–6 s video character sheet used as performance/voice/style reference for a character inside a larger scene stays here and is tagged in `CHARACTERS:`; a video reference used only as mood/pacing inspiration also stays here and becomes a described look plus rhythm across `GENERAL STYLE:`, `VISUAL LOOK:`, and `SHOT n:`. An image character sheet given with a request for a video character sheet belongs to `characterperformance`; an image sheet used as identity inside a larger scene stays here.

**Vague input.** Infer the cheapest sensible defaults (single shot, 5–8 s, photoreal, native audio only if the tool supports it) and state them in the delivery header. Ask at most 2–3 concise questions, only about what the generator would otherwise guess wrong: first frame, who wins or what changes, how it ends.

---

## Workflow

```markdown
Prompt Build Checklist:
- [ ] 0. Route (Master router): stay, or hand to a standalone skill
- [ ] 1. Intake: mode, target generator, duration, assets, active companions, spoken language
- [ ] 2. Read as a director: call `sequencing` (beats), `acting` (characters), `fighting` (combat), `anamorphic` (look) as triggered; pace and one state change per shot
- [ ] 3. Draft into the canonical 8-section prompt structure (below) at the precision the shot needs
- [ ] 4. Compose pass: slot in companion-skill content (references/companion-skills.md)
- [ ] 5. Capability check: adapt internal `@tags`, timing/brackets, and `SOUND:` for the target generator while keeping the exact labeled structure
- [ ] 6. Lint (internal self-check, via stdin or temp file): python3 scripts/lint_prompt.py - --duration S
- [ ] 7. Deliver header + one code block
```

**1. Intake.** Establish:
- **Mode**: text-to-video, image-to-video (start/end frame), reference-to-video (tagged `@Image` / `@Video` assets), or extend/continue (for motion/camera transfer or subject/object swaps on an existing video, route to `videoedit`).
- **Target generator** and its **duration cap**. Never assume the cap; read it from the user or the tool's UI. If no generator is named, write the universal labeled form and say so.
- **Assets** (images, videos, audio) and their tags.
- **Spoken language** of any dialogue. Dialogue stays in the spoken language; everything else is English.

If the idea is ambiguous, close the gaps in conversation first: blocking, angle, light, timing, character behavior, the first frame, how it ends. The generator fills every gap itself, usually not the way intended. Ask concise questions; do not interrogate when the answer would not change the prompt.

**2. Read as a director.** Dramatic structure (goal, obstacle, reversal, what changes in the viewer's verdict) belongs to `sequencing`; run it first for multi-beat pieces or flat prompts. Here, decide only pace and the one visible state change per shot: a confession gets air, held shots and silence; action gets compression and short cuts; a reveal lands on one held close-up.

**5. Capability check.** Before finalizing, settle what the target supports: native audio, multi-shot or timecodes, reference tags, first/last frame, a negative-prompt field, duration and aspect options. Adapt internal syntax per [generator-adaptation.md](references/generator-adaptation.md) while **always keeping the canonical labeled structure**. Never research models on the fly—flag any unconfirmed UI setting in the delivery header.

---

## Canonical output format

**Every Shotwriter prompt always uses this exact labeled structure**, regardless of target generator or shot count. Keep each section in this exact order so prompts stay organized, scannable, and easy to edit:

```text
GENERAL STYLE: [Medium/format (e.g., cinematic film, raw documentary, animation) and genre/mood aesthetic (e.g., modern neo-western / 90s retro / moody neo-noir).]

CHARACTERS: [Character(s) description + apparent age (e.g., in his early 30s, or user-supplied exact age) + tag such as @image1 is a role/archetype wearing clothing + tag such as @image2, accessories/gear + tag such as @image3, secondary accessory/prop + tag such as @image4, and mount/vehicle/tool + tag such as @image5. Write "None (environment/product focus)" if no characters appear.]

ENVIRONMENT: [Location setting and tag such as @image6. Important foreground/midground/background architecture, terrain, furniture, vegetation, vehicles, or background elements. Atmospheric texture, e.g., dust / fog % / haze distance / rain reflections / heat shimmer / smoke.]

VISUAL LOOK: [Lighting conditions, direction, and Kelvin (e.g., warm golden-hour sunlight from camera-left at 3200K / cool neon night / soft overcast daylight at 5600K). Film stock/look (e.g., Kodak Vision3 250D / Kodak Vision3 500T or photochemical description), grain level (keep fine/shadow-only so faces stay clean; avoid "unretouched skin texture") or no grain, color palette (material + light + role), contrast, highlight/shadow treatment, and motion blur or no blur.]

SHOT 1: [(timecode / duration) — Shot size + camera angle + movement + lens/FOV (e.g., 47° FOV). First-frame position and establishing movement/action, atmospheric or lighting interaction (e.g., long shadows stretching / dust kicking up / reflections moving across the subject), and END STATE.]
PERFORMANCE: [Compiled from `acting`: character's unspoken intention/tactic aimed at a visible target, physical attitude (posture, weight, hands), and living eye-work/natural facial readiness without stiff muscle puppetry or bare emotion adverbs.]

SHOT 2: [(repeat SHOT n + PERFORMANCE for as many shots/cuts as needed; omit SHOT 2 for a single continuous shot) — (timecode / HARD CUT) — Shot size + camera angle + movement + lens/FOV. Establishing movement/action, atmospheric or lighting interaction, and END STATE.]
PERFORMANCE: [Compiled from `acting` for this shot's characters and silent listeners.]

LOCKS: [Continuity invariants and guardrails held across all shots: consistent character identity, wardrobe, and carried state (e.g., wet, damaged, or held items persist across cuts); reference backdrop, lighting, and pose are not inherited; prop state/placement and lighting direction; cut and lens discipline (e.g., cuts only at stated points / one continuous shot, locked FOV with no drift); grounded physics (mass, inertia, contact); FIGHT STYLE LOCK verbatim if combat applies; and brief closing exclusions (e.g., no subtitles, no on-screen text, no watermarks, no logos).]

SOUND: [Diegetic sounds directly matching the actions and environment (e.g., footsteps, engines, creaks, wind, fizz, metallic clinks) layered with ambient texture, plus spoken dialogue in quotes attached to a named speaker and optional score/music style reinforcing genre, emotion, and pacing.]
```

**How every domain maps cleanly into this 8-section structure:**

| Domain / Companion | Home Section(s) | Rules |
| :--- | :--- | :--- |
| Medium, genre & aesthetic | `GENERAL STYLE:` | Concrete medium + genre/mood aesthetic (no empty hype words like `8K`, `epic`, `masterpiece`). |
| Characters, sheets, wardrobe, gear, props, mounts & `@tags` | `CHARACTERS:` | Declare each character/asset `@tag` with its exact role once (`100% matches the reference`); include every human character's apparent age (`in his early 30s` or user-given age) even with `fidicast` sheets, omit facial/hairline prose, and state only scene condition (wet/torn). Never put raw `@tags` in `SHOT n:` unless the asset appears in that shot. |
| Location, depth layers & atmosphere | `ENVIRONMENT:` | Declare location `@tags`, foreground / midground / background geography, surfaces, and measured atmosphere (`fog density 40%, haze at 15 meters`). |
| Light, Kelvin, film stock/grain, color, contrast, blur | `VISUAL LOOK:` | Source, direction, exposure, key/fill, Kelvin (`3200K`/`4000K`/`5600K`/`8500K`), color via material + light + role, film stock/look (e.g. `Kodak Vision3 250D` / `500T` or photochemical wording from `anamorphic`), grain (keep subtle/shadow-only; never use `"unretouched skin texture"`), contrast, highlight/shadow, motion blur (`1/48s` or none). |
| Dramatic beats & state changes (`sequencing`) | `SHOT 1:` … `SHOT n:` | `sequencing` decides beat order and visible state changes (`END STATE:`). Never inject `[TAG: ...]` markup or Story Goal arcs inside the prompt. |
| Shot size, angle, camera, FOV/lens (`anamorphic`), blocking, action, light interaction | `SHOT 1:` … `SHOT n:` | Open `SHOT 1:` on a non-empty first frame. Put shot duration/timecode, shot size, camera angle, one camera move, FOV° + `"lens locked for the whole shot"` (plus `anamorphic` focus anchor, oval bokeh, and motivated streak flare), one primary action (or `fighting` beats), physical light/atmosphere interaction, and `END STATE:`. |
| Acting, subtext, eye-work & physical attitude (`acting`) | `PERFORMANCE:` (directly under each `SHOT n:`) | Run `acting`'s Ladder internally, then compile each visible character's (and silent listener's) unspoken intention/tactic aimed at a visible target, physical attitude/posture/hands, and natural eye-work directly into `PERFORMANCE:`. Do **not** output separate `ACTING TASK` blocks above `SHOT 1:`. |
| Continuity, lens/cut locks, physics & combat lock (`fighting`) | `LOCKS:` | Keep consistent identity/wardrobe/carried state, `"reference backdrop, lighting, and pose are not inherited"`, light direction, cut discipline (`"One continuous shot..."` or `"Cuts only at stated points..."`), `"locked FOV with no drift"`, grounded mass/inertia/contact physics, verbatim `FIGHT STYLE LOCK` when combat applies, and brief closing exclusions (`no subtitles, no on-screen text, no watermarks, no logos`). |
| Diegetic audio, ambience, dialogue & score | `SOUND:` | Tie sounds to on-screen causes; put spoken dialogue in quotes attached to a named speaker; include optional score/music style. **Omit `SOUND:` only when the target generator is video-only or the clip is intentionally silent.** |

Each detail appears **once, in its home section**; say each important thing once, clearly—repetition dilutes attention.

---

## Generator formatting discipline

Keep this exact labeled template (`GENERAL STYLE:` through `SOUND:`) across every video generator. Adapt only internal details when a tool requires it ([generator-adaptation.md](references/generator-adaptation.md)):

- **Single shot vs. multishot:** A single continuous take has only `SHOT 1:` + `PERFORMANCE:` (no `SHOT 2:`), with `"One continuous shot, the camera does not cut on its own"` in `LOCKS:`. Multi-cut scenes add `SHOT 2:` + `PERFORMANCE:`, `SHOT 3:` + `PERFORMANCE:`, etc., with explicit `HARD CUT`s (and contiguous `0.0–X.Xs` timestamps when timing matters).
- **Tags vs. tagless tools:** Use `@image1` / `@char_hero` / `@Video 1` inside `CHARACTERS:` and `ENVIRONMENT:` when the tool supports tags; for tagless tools, write prose role descriptions inside `CHARACTERS:` / `ENVIRONMENT:` and list the attach order in the delivery header.
- **Bracket camera commands (e.g., Hailuo):** Keep the labeled structure and insert the generator's bracket command (such as `[Push in]`) inside the `SHOT n:` line at the camera instruction.
- **Image-to-video (start frame):** Keep the exact labeled sections; keep `CHARACTERS:`, `ENVIRONMENT:`, and `VISUAL LOOK:` minimal and anchored to `@Image 1` (`"matches @Image 1; reference traits not re-described"`), and put motion, camera move, and `END STATE` inside `SHOT 1:`.
- **Video-only / silent clips:** Omit `SOUND:` and flag `Audio off` in the delivery header.

Rules that hold in every shot: visible language, one primary action per shot, one camera instruction per shot, a stated `END STATE`, and concise density matched to clip length.

---

## Writing rules

- **Positive phrasing.** Describe the target state: ❌ "does not fall backward" → ✅ "stays upright, feet planted". Models attend to named tokens, so a forbidden word often gets rendered. Exceptions: a short closing exclusion line for subtitles, text and watermarks when the generator tends to add them, and a short noun list in a dedicated negative-prompt field when one exists. Never build a negation wall.
- **Speeds in km/h, atmosphere in % or meters.** ❌ "fast", "light fog" → ✅ "moves at 40 km/h", "fog density 40%, haze visible at 15 meters". Build atmosphere in steps across shots (20% → 40% → 60%).
- **Scale by human height.** ❌ "huge" → ✅ "as tall as four humans stacked head to toe".
- **Left/right is from the camera's view.**
- **Environment interaction stated physically**: snow melts on skin, rain runs down hair, wind moves fabric.
- **Performance belongs to `acting` and lives in `PERFORMANCE:`**. Compile `acting`'s intention/tactic, visible gaze target, and physical attitude into each shot's `PERFORMANCE:` line. Never write bare emotion adverbs (`sadly`, `angrily`, `nervously`) or stiff facial-muscle puppetry (`brows lift`, `eyes widen`, `lips quiver`, `tears well`, `stares into space`) in `SHOT n:` or `PERFORMANCE:`. Without `acting`, give concrete physical business aimed at a visible target (see [companion-skills.md](references/companion-skills.md)).
- **No camera-body, lens-brand, or director names, no signature-work references.** Camera/lens brands and directors (`ARRI`, `RED`, `Panavision`, `Cooke`, `Zeiss`, `Leica`, `Nolan`, `Fincher`, `Deakins`) get ignored or leak logos/artifacts. Describe optical behavior instead. **Exception:** named film-stock look references (e.g., `Kodak Vision3 250D`, `Kodak Vision3 500T`) are permitted inside `VISUAL LOOK:` alongside grain/contrast descriptions.
- **Color via material + light + role** in `VISUAL LOOK:`: "crimson silk scarf catching cold tungsten spill from the corridor", not "she wears red".
- **Environment in layers**: foreground / midground / background in `ENVIRONMENT:`. White balance in Kelvin in `VISUAL LOOK:`, fixed within a scene (3200K / 4000K / 5600K / 8500K).
- **Camera language is concrete and motivated** in `SHOT n:`: shot size + duration/timecode, camera angle, movement, FOV°, reason. "Medium close-up (0.0–4.0s) — Low-angle 18° dolly-in, slow push from waist to chest as she realizes." "Two-shot (0.0–5.0s) — Static 47° eye-level, locked off, lets the silence sit." Details, FOV steps and techniques: [camera-and-light.md](references/camera-and-light.md).
- **Blocking.** State where each character stands, sits, moves; what hands do; what sits between them inside `SHOT 1:`'s opening frame (and subsequent shots). "She sits across from him in the diner booth, knees touching under the table" beats "they sit and talk".
- **Continuity** (hold in `LOCKS:`): carried state (wet/dry/bloodied), appearance not drifting, reference backdrop/pose not inherited, one time of day and weather per location.
- **English prompts**; dialogue in its spoken language.

---

## Context isolation

Each generation is a blank slate with no memory of previous shots. A prompt is a sealed single-shot document. Do not carry in scene numbers, script headings, summaries of prior scenes, unused tags or characters, "as above / continues" phrasing, or people and props the shot does not need. Chain separate generations through a stated `END STATE:` at the close of the final `SHOT n:` and a matching opening frame in the next prompt's `SHOT 1:` ([timing-and-continuity.md](references/timing-and-continuity.md)).

---

## Audio (`SOUND:`)

Include `SOUND:` when the generator produces native audio and the scene calls for sound (omit `SOUND:` for video-only generators or silent clips). Put diegetic sounds tied to visible actions ("rain tapping the glass", "the cap clicks open") plus ambient texture first, spoken dialogue in quotes attached to a named speaker with brief vocal tone only when needed (says quietly: "…")—leaving intention and subtext in `PERFORMANCE:`—and optional score/music style last. Name the spoken language when it is not English. Audio-less or subtitle problems and fixes: [troubleshooting.md](references/troubleshooting.md).

---

## Cuts, timing and references (summary)

- **Pick the precision the shot needs**: single continuous oner (`SHOT 1:` + `PERFORMANCE:` only) → sequential shots (`SHOT 1:`, `SHOT 2:` without timecodes) → timed multishot (`SHOT 1: (0.0–4.0s)`, `SHOT 2: (4.0–7.0s, HARD CUT at 4.0s)`). Lock cut discipline inside `LOCKS:`.
- **Timed shots** carry `(start–end s)` at the head of `SHOT n:` and close with `END STATE:`. Stages never overlap or leave gaps; the last ends exactly at the generation length.
- **References**: declare each `@tag` with its role inside `CHARACTERS:` or `ENVIRONMENT:` (never just "use image 3"); text carries only what the image cannot (mechanisms, order of actions, small text). Never place an `@tag` inside a `SHOT n:` where the object is absent.
- Full rules: [timing-and-continuity.md](references/timing-and-continuity.md), [assets-and-references.md](references/assets-and-references.md). Seedance/Higgsfield specifics (Elements, voice lock, 30-second timelines): [seedance-higgsfield.md](references/seedance-higgsfield.md).

---

## Delivery

Return, in this order:
1. **Header (3–5 lines, plain text)**: target generator and mode, duration, settings to set in the tool (aspect ratio, resolution, audio on/off, shot count — e.g. single shot or 3 shots / 2 cuts), assets to attach in order, and one line listing any active companion slots (including `sequencing`'s Story Goal / Value Shift summary when active).
2. **One fenced code block** containing only the ready-to-paste prompt.
3. **Optional one-liner** naming the single most likely failure and the one change to try first.

One prompt per generation. Offer variants only when asked, and vary one thing at a time. Communicate with the user in their language.

---

## Checklist before delivery

- [ ] Strictly follows the 8-section order: `GENERAL STYLE:`, `CHARACTERS:`, `ENVIRONMENT:`, `VISUAL LOOK:`, `SHOT 1:` + `PERFORMANCE:` (through `SHOT n:` + `PERFORMANCE:`), `LOCKS:`, and `SOUND:` (unless video-only/silent)
- [ ] Every `SHOT n:` pairs with a `PERFORMANCE:` line right below it; no separate `ACTING TASK` header blocks above `SHOT 1:`
- [ ] `PERFORMANCE:` holds compiled `acting` direction (intention, target-directed eye-work, physical attitude, natural facial readiness) with zero stiff facial-muscle puppetry or bare emotion adverbs
- [ ] Every human character in `CHARACTERS:` includes an apparent age anchor (`in his early 30s` or user-supplied age), with no hairline/feature prose fighting `@tags` and no `"unretouched skin texture"` aging faces in `VISUAL LOOK:`
- [ ] Everything visible and measurable: speeds (`km/h`), atmosphere (`%` or meters), human-height scale, Kelvin lighting, grain/contrast/blur in `VISUAL LOOK:`
- [ ] Positive phrasing; only sanctioned exclusion lines (`LOCKS:`)
- [ ] No camera-body, lens-brand, or director names (`ARRI`, `Cooke`, `Nolan`); film-stock look names (e.g., `Kodak Vision3 250D/500T`) permitted only inside `VISUAL LOOK:`
- [ ] Tags: match tool capability (`@tags` declared with roles inside `CHARACTERS:`/`ENVIRONMENT:`, or prose roles + attach order in header when tagless); no unused tag inside a specific `SHOT n:` where the asset is absent
- [ ] FOV from the step table (or `anamorphic`'s explicit value) in each `SHOT n:`; `"locked FOV with no drift"` in `LOCKS:`; left/right from the camera
- [ ] One primary action and one camera instruction per shot; `SHOT 1:` opens non-empty; every `SHOT n:` ends with `END STATE:`
- [ ] Timeline contiguous and ends exactly at the duration; cut discipline locked in `LOCKS:`
- [ ] Companion content inserted once, in its home section, with no contradictions; fight prompts end `LOCKS:` with the verbatim `FIGHT STYLE LOCK` from `fighting`
- [ ] Request routed to a standalone skill when it was a story-from-zero, character sheet, character performance clip, video edit, or standalone still-image anamorphic plate
- [ ] Dialogue in quotes with a named speaker in `SOUND:`; `SOUND:` omitted only if the generator is video-only or the clip is silent
- [ ] Sealed: no memory of other shots
- [ ] `scripts/lint_prompt.py` run via stdin and warnings resolved or justified

---

## References and tools

- [companion-skills.md](references/companion-skills.md): ownership map and hand-off rules for sequencing / acting / anamorphic / fighting, routing to the standalone skills, absent-companion fallbacks, precedence and conflicts.
- [camera-and-light.md](references/camera-and-light.md): shot sizes, FOV steps, camera movement, framing techniques, extreme-FOV consistency stack, light and color.
- [timing-and-continuity.md](references/timing-and-continuity.md): cut types, timecode formats, stage headings, END STATE, mechanisms, chaining generations, whip-pan and speed modes.
- [assets-and-references.md](references/assets-and-references.md): tagging, role lines, reference priority, image-to-video, video references (`videoedit` boundary), fixing one element.
- [generator-adaptation.md](references/generator-adaptation.md): capability switches and common wrapper adjustments across video generators.
- [seedance-higgsfield.md](references/seedance-higgsfield.md): Higgsfield Elements, voice lock, 30-second timeline workflow.
- [troubleshooting.md](references/troubleshooting.md): symptom → fix table and the iteration protocol.
- [prompt-examples.md](examples/prompt-examples.md): worked prompts in the canonical 8-section format (single take, timed multishot composed with companions, image-to-video, repair, and fighting).
- `scripts/lint_prompt.py`: deterministic prompt linter (negation, forbidden names, vague words, timeline math, tag usage, context leaks, length).

---

## Output contract

This skill delivers **prompts as text in the chat** (in a code block, ready to paste): video prompts. Never create, save or attach video, image or prompt files unless the user explicitly asks. The agent does not generate videos or images itself; the user takes the prompt to an AI generator, or the agent submits it there only when the user asks. Lint scripts, when present, are optional internal self-checks: pipe the draft through stdin or a throwaway temp file, never leave files behind, and if no shell is available, self-check against the skill's checklist instead.
