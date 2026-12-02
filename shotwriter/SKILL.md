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

**Reading references.** An image reference: identify what it defines (identity, location, product, style, first frame) and tag it by role; do not re-describe what the image already carries. A video reference given with a request to copy motion/camera or swap an object/subject inside the clip belongs strictly to `videoedit`. A finished `characterperformance` 3–6 s video character sheet used as performance/voice/style reference for a character inside a larger scene stays here and is tagged in `ACTIVE REFERENCES`; a video reference used only as mood/pacing inspiration also stays here and becomes a described look plus rhythm. An image character sheet given with a request for a video character sheet belongs to `characterperformance`; an image sheet used as identity inside a larger scene stays here.

**Vague input.** Infer the cheapest sensible defaults (single shot, 5–8 s, photoreal, native audio only if the tool supports it) and state them in the delivery header. Ask at most 2–3 concise questions, only about what the generator would otherwise guess wrong: first frame, who wins or what changes, how it ends.

---

## Workflow

```markdown
Prompt Build Checklist:
- [ ] 0. Route (Master router): stay, or hand to a standalone skill
- [ ] 1. Intake: mode, target generator, duration, assets, active companions, spoken language
- [ ] 2. Read as a director: call `sequencing` (beats), `acting` (characters), `fighting` (combat), `anamorphic` (look) as triggered; pace and one state change per shot
- [ ] 3. Draft the content layers (below) at the precision the shot needs
- [ ] 4. Compose pass: slot in companion-skill content (references/companion-skills.md)
- [ ] 5. Capability check + render for the target generator
- [ ] 6. Lint (internal self-check, via stdin or temp file): python3 scripts/lint_prompt.py <prompt.txt> [--duration S]
- [ ] 7. Deliver header + one code block
```

**1. Intake.** Establish:
- **Mode**: text-to-video, image-to-video (start/end frame), reference-to-video (tagged `@Image` / `@Video` assets), or extend/continue (for motion/camera transfer or subject/object swaps on an existing video, route to `videoedit`).
- **Target generator** and its **duration cap**. Never assume the cap; read it from the user or the tool's UI. If no generator is named, write the universal labeled form and say so.
- **Assets** (images, videos, audio) and their tags.
- **Spoken language** of any dialogue. Dialogue stays in the spoken language; everything else is English.

If the idea is ambiguous, close the gaps in conversation first: blocking, angle, light, timing, character behavior, the first frame, how it ends. The generator fills every gap itself, usually not the way intended. Ask concise questions; do not interrogate when the answer would not change the prompt.

**2. Read as a director.** Dramatic structure (goal, obstacle, reversal, what changes in the viewer's verdict) belongs to `sequencing`; run it first for multi-beat pieces or flat prompts. Here, decide only pace and the one visible state change per shot: a confession gets air, held shots and silence; action gets compression and short cuts; a reveal lands on one held close-up.

**5. Capability check.** Before rendering, settle what the target supports: native audio, multi-shot or timecodes, reference tags, first/last frame, a negative-prompt field, duration and aspect options. Adapt per [generator-adaptation.md](references/generator-adaptation.md). Never research models on the fly—use the universal layers and flag any unconfirmed UI setting in the delivery header.

---

## Content layers

Write the layers in this order, using only those the shot needs. Context and references first, then performance tasks (above any timeline), then space and timing, then action and physics, then descriptive style in the layer that governs it, then a technical-style suffix, then locks.

```text
SCENE CONTEXT        1–2 sentences: what happens, where, when. Character geo-positions.
ACTIVE REFERENCES    @tag = what it defines, minimal critical details, "100% matches the reference".
ACTING TASK          (acting matters) `acting` skill blocks, placed above the timeline, verbatim in labeled prompts.
LOCATION MAP         Foreground / midground / background, camera position, light origin, movement paths.
FIRST FRAME          Who is where: positions, orientation, gaze. Composition rule for this scene.
FORMAT MODE          One continuous shot | SHOT 1…SHOT 2… | timed HARD CUTs at stated seconds.
OPTICS               Shot size + FOV per segment. Lens look from `anamorphic` when active. Multishot: "no drift mid-segment".
CAMERA               Operator behavior: height, distance, movement, focus.
ACTION               Events at needed precision. Camera motion and subject motion stated separately. Fights: beats from `fighting`, verbatim limbs/targets/reactions.
PHYSICS              Mass, inertia, contact, fluids, particles.
LIGHTING             Source, direction, exposure. Priority block.
COLOR GRADE          (strong grade only) palette as material + light + role.
WARDROBE             (costume matters) from the character sheet; text states only changes or condition.
AUDIO                Only the needed sound, line, or music.
STYLE                Technical suffix: overall look, photoreal. Grain and film-stock wording from `anamorphic`. No director or equipment names.
OUTPUT SETTINGS      (format must be pinned) real-time vs slow-mo per segment; aspect only if the tool has no aspect control.
POSITIVE LOCKS       Short fixers in positive form; continuity lives here.
```

In a **timed multishot**, `OPTICS`, `CAMERA`, and `ACTION` (plus an `END STATE`) live inside each timestamped stage under `FORMAT MODE`, while shared layers (`SCENE CONTEXT`, `ACTIVE REFERENCES`, `ACTING TASK`, `PHYSICS`, `LIGHTING`, `AUDIO`, `STYLE`, `POSITIVE LOCKS`) wrap around the stages.

**Style is distributed, not a prefix.** Nothing style-related opens the prompt; it opens on `SCENE CONTEXT` or `ACTIVE REFERENCES`. Each aspect lives in the layer that already governs it:

| Aspect | Home layer | Write |
| :--- | :--- | :--- |
| Lighting | LIGHTING | source, direction, exposure, key/fill, haze for THIS scene |
| Color / grade | COLOR GRADE, or folded into LOCATION + LIGHTING when naturalistic | palette as material + light beam + role, never a flat list |
| Lens look (aperture, bokeh, flare, grain, film stock, scope) | OPTICS / STYLE, written by `anamorphic` | its evidence wording, not restated here |
| Acting, eye-work, skin and face cues | ACTING TASK, written by `acting` | its blocks (verbatim in labeled form, folded in prose) |
| Physics | PHYSICS | gravity, inertia, contact shadows, fluids |
| Composition | FIRST FRAME | framing rule for this scene; everyone moving from frame one |
| Continuity | POSITIVE LOCKS | identical characters, props, environment across cuts |
| Format, fps | STYLE + OUTPUT SETTINGS at the end, before LOCKS | "8K" sets detail intent, not output size |

A naturalistic single take may need none of `COLOR GRADE`, `WARDROBE` or `OUTPUT SETTINGS`. A graded multi-segment piece earns the full suffix stack. If the user supplies their own prefix or block text, use it verbatim.

Place `OPTICS`/`CAMERA` after subject and identity are established and before style. Opening with the lens competes with identity; burying it at the end gets FOV ignored.

**A lock** is a short fixer next to what it protects (`"headlights stay glowing in every shot"`). Write densely where control matters and sparsely where it does not. Say each important thing once, clearly; repetition dilutes attention.

---

## Render for the target

The layers are content; the wrapper depends on the generator.

| Wrapper | Use for | How |
| :--- | :--- | :--- |
| **Labeled layers** (default) | Multi-cut, multi-reference, timed, long or action/dialogue-heavy generations; Seedance/Higgsfield; any unnamed generator | Headings as written above, each layer concise |
| **Prose paragraph** | Short single shots; generators that favor flowing text (Veo, Sora, Runway, Luma, LTX) | Same layer order in one flowing present-tense paragraph: context & subject → performance & action → camera & lens → setting, light & physics → audio → end state, style & locks (4–8 sentences for a simple shot; longer when carrying composed companion slots) |
| **Bracket camera** | Generators with a camera command list (e.g. Hailuo) | Prose paragraph + the generator's bracket command at the matching point |

Rules that hold in every wrapper: visible language, one primary action per shot, one camera instruction per shot, a stated end state. Keep prompts as short as the control they need; a one-action 5-second clip rarely wants 300 words.

---

## Writing rules

- **Positive phrasing.** Describe the target state: ❌ "does not fall backward" → ✅ "stays upright, feet planted". Models attend to named tokens, so a forbidden word often gets rendered. Exceptions: a short closing exclusion line for subtitles, text and watermarks when the generator tends to add them, and a short noun list in a dedicated negative-prompt field when one exists. Never build a negation wall.
- **Speeds in km/h, atmosphere in % or meters.** ❌ "fast", "light fog" → ✅ "moves at 40 km/h", "fog density 40%, haze visible at 15 meters". Build atmosphere in steps across shots (20% → 40% → 60%).
- **Scale by human height.** ❌ "huge" → ✅ "as tall as four humans stacked head to toe".
- **Left/right is from the camera's view.**
- **Environment interaction stated physically**: snow melts on skin, rain runs down hair, wind moves fabric.
- **Performance belongs to `acting`.** Write no emotion labels, facial cues or acting adverbs. Without that skill, give concrete physical business aimed at a visible target (see [companion-skills.md](references/companion-skills.md)).
- **No camera, lens, film or director names, no signature-work references.** They get ignored or break complex moves. Describe the look instead.
- **Color via material + light + role**: "crimson silk scarf catching cold tungsten spill from the corridor", not "she wears red".
- **Background in layers**: foreground / midground / background. White balance in Kelvin, fixed within a scene (3200K / 4000K / 5600K / 8500K).
- **Camera language is concrete and motivated**: FOV°, height, movement, reason. "Low-angle 18° dolly-in, slow push from waist to chest as she realizes." "Static 47° two-shot, eye-level, locked off, lets the silence sit." Details, FOV steps and techniques: [camera-and-light.md](references/camera-and-light.md).
- **Blocking.** State where each character stands, sits, moves; what hands do; what sits between them. "She sits across from him in the diner booth, knees touching under the table" beats "they sit and talk".
- **Continuity** (hold in mind): carried state (wet/dry/bloodied), appearance not drifting, one time of day and weather per location.
- **English prompts**; dialogue in its spoken language.

---

## Context isolation

Each generation is a blank slate with no memory of previous shots. A prompt is a sealed single-shot document. Do not carry in scene numbers, script headings, summaries of prior scenes, unused tags or characters, "as above / continues" phrasing, or people and props the shot does not need. Chain generations through a stated end state and a matching first frame, never through references to "the previous shot" ([timing-and-continuity.md](references/timing-and-continuity.md)).

---

## Audio

Include audio when the generator produces native audio and the scene calls for sound (omit for video-only generators or silent clips). Dialogue goes in quotes, attached to a named speaker, with brief vocal tone only when needed (says quietly: "…")—leave gaze and subtext to `acting` when active. Put ambience and effects in plain prose tied to on-screen causes ("rain tapping the glass", "the cap clicks open"). Name the spoken language when it is not English. Audio-less or subtitle problems and fixes: [troubleshooting.md](references/troubleshooting.md).

---

## Cuts, timing and references (summary)

- **Pick the precision the shot needs**: single oner → `SHOT 1…SHOT 2…` without timecodes → timed multishot with `HARD CUT`s at stated seconds → freestyle b-roll. When cuts are specified, lock that the camera adds none of its own.
- **Timed stages** lead with the timestamp, then `SHOT n`, and close with an `END STATE`. Stages never overlap or leave gaps; the last ends exactly at the generation length.
- **References**: say what each one defines, never just "use image 3"; text carries only what the image cannot (mechanisms, order of actions, small text). Never place an `@tag` in a shot where the object is absent.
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

- [ ] Opens on `SCENE CONTEXT` / `ACTIVE REFERENCES` (or subject & context in prose); no style prefix
- [ ] `ACTING TASK` blocks placed above the timeline (verbatim in labeled prompts; folded cleanly in prose)
- [ ] Each style aspect sits in its home layer; technical suffix last, before `POSITIVE LOCKS`
- [ ] Everything visible and measurable: speeds, atmosphere, scale, Kelvin
- [ ] Positive phrasing; only sanctioned exclusion lines
- [ ] No camera/lens/film/director names; no emotion labels, facial cues or lens-look details written outside their owning skill
- [ ] Tags: match tool capability (exact `@tags` when supported, prose roles + attach order when unknown/tagless); each tag used only where its object is present; each role stated
- [ ] FOV from the step table (or `anamorphic`'s explicit value); `no drift mid-segment` in multishots; left/right from the camera
- [ ] One primary action and one camera instruction per shot; first frame non-empty; every stage (and single shot) has an `END STATE`
- [ ] Timeline contiguous and ends exactly at the duration; cuts locked if specified
- [ ] Companion content inserted once, in its slot, with no contradictions; fight prompts end with the FIGHT STYLE LOCK from `fighting`
- [ ] Request routed to a standalone skill when it was a story-from-zero, character sheet, character performance clip, video edit, or standalone still-image anamorphic plate
- [ ] Dialogue in quotes with a named speaker; audio only if the generator supports it
- [ ] Sealed: no memory of other shots
- [ ] `scripts/lint_prompt.py` run and warnings resolved or justified

---

## References and tools

- [companion-skills.md](references/companion-skills.md): ownership map and hand-off rules for sequencing / acting / anamorphic / fighting, routing to the standalone skills, absent-companion fallbacks, precedence and conflicts.
- [camera-and-light.md](references/camera-and-light.md): shot sizes, FOV steps, camera movement, framing techniques, extreme-FOV consistency stack, light and color.
- [timing-and-continuity.md](references/timing-and-continuity.md): cut types, timecode formats, stage headings, END STATE, mechanisms, chaining generations, whip-pan and speed modes.
- [assets-and-references.md](references/assets-and-references.md): tagging, role lines, reference priority, image-to-video, video references (`videoedit` boundary), fixing one element.
- [generator-adaptation.md](references/generator-adaptation.md): capability switches and common wrapper adjustments across video generators.
- [seedance-higgsfield.md](references/seedance-higgsfield.md): Higgsfield Elements, voice lock, 30-second timeline workflow.
- [troubleshooting.md](references/troubleshooting.md): symptom → fix table and the iteration protocol.
- [prompt-examples.md](examples/prompt-examples.md): worked prompts in each wrapper, a prompt composed with sequencing + acting + anamorphic + fidicast, image-to-video, and a before/after repair.
- `scripts/lint_prompt.py`: deterministic prompt linter (negation, forbidden names, vague words, timeline math, tag usage, context leaks, length).

---

## Output contract

This skill delivers **prompts as text in the chat** (in a code block, ready to paste): video prompts. Never create, save or attach video, image or prompt files unless the user explicitly asks. The agent does not generate videos or images itself; the user takes the prompt to an AI generator, or the agent submits it there only when the user asks. Lint scripts, when present, are optional internal self-checks: pipe the draft through stdin or a throwaway temp file, never leave files behind, and if no shell is available, self-check against the skill's checklist instead.
