# Companion Skills — Ownership Contract

Scope: Shotwriter is the **master**. It calls four **companions** itself: **`sequencing`**, **`acting`**, **`anamorphic`**, **`fighting`**. Each owns one domain completely. Shotwriter does not restate, summarize or second-guess that domain; it hands off to it and wraps the result. Four other skills are **standalone** (`storybuilder`, `fidicast`, `characterperformance`, `videoedit`): Shotwriter routes to them, never composes them (see [Standalone skills](#standalone-skills)).

## Contents
- [Division of labor](#division-of-labor)
- [Ownership map: who writes what](#ownership-map-who-writes-what)
- [Hand-off rules](#hand-off-rules)
- [When a companion is absent](#when-a-companion-is-absent)
- [Precedence and conflicts](#precedence-and-conflicts)
- [Compose pass](#compose-pass)
- [Standalone skills](#standalone-skills)
- [Other skills](#other-skills)

---

## Division of labor

```text
sequencing → dramatic spine, beat order, causal anchors between prompts
fighting   → fight choreography beats, reactions, FIGHT STYLE LOCK
acting     → ACTING TASK blocks (performance, eye-work)
anamorphic → lens / aperture / bokeh / flare / grain / film stock / 2.39:1 look
        ↓
shotwriter → everything else, plus assembly, model wrapper, timing grid, locks, lint
```

Shotwriter owns: the canonical 8-section format (`GENERAL STYLE:`, `CHARACTERS:`, `ENVIRONMENT:`, `VISUAL LOOK:`, `SHOT n:` + `PERFORMANCE:`, `LOCKS:`, `SOUND:`), blocking and first frame, how actions and physical processes are written, camera movement, shot size and FOV step selection, light/color/atmosphere, physics, audio, cuts and timing, asset tagging for video, locks, delivery.

## Ownership map: who writes what

| Topic | Owner | Shotwriter's job |
| :--- | :--- | :--- |
| Dramatic structure: goal, obstacle, tactic, reversal, value shift; deciding which beats exist and in what order; jeopardy; causal anchors between prompts; prompt-chain audits | `sequencing` | Take its beats as the `SHOT 1:`, `SHOT 2:`… shot list and `END STATE:`s; never invent or reorder beats, never judge dramatic strength |
| Emotion, subtext, motive/goal/obstacle/tactic, eye-work, listeners, facial cues, breath/blink continuity, fixing dead or overplayed faces | `acting` | Run its Ladder, then compile each shot's performance directly into `PERFORMANCE:` beneath `SHOT n:` (plus continuity in `LOCKS:` if shared); never write bare emotion labels, stiff facial-muscle puppetry, catch-light fixes, or separate `ACTING TASK` headers above `SHOT 1:` |
| Anamorphic look: focal-by-job, T-stop tiers, oval bokeh, streak flare, focus anchoring, diopters/ND, film stock wording, grain, 2.39:1, static camera anchor for wides, the still tech tail | `anamorphic` | Place photochemical/grain/contrast/blur evidence in `VISUAL LOOK:` and FOV/focus/bokeh/flare evidence in `SHOT n:`; never restate its tables or still tech tail |
| Fight choreography: discipline (JKD, Wing Chun, boxing, MMA, sword), stance geometry, strike/cut beats, targets, opponent reactions, impact sounds, FIGHT STYLE LOCK | `fighting` | Fold stance geometry and beats into `SHOT n:` with limbs, targets, and reactions verbatim; reaction physics into `SHOT n:`/`LOCKS:`; impact sounds into `SOUND:`; end `LOCKS:` with its verbatim lock |
| Character identity design: three-panel sheets, face lock, turnaround, outfit swaps, sheet render style, neutral-lit reference standards | `fidicast` | Tag the finished sheet in `CHARACTERS:` and lock `"reference backdrop, lighting, and pose are not inherited"` in `LOCKS:`; never write sheet prompts or re-specify identity details the sheet carries |
| Canonical 8-section structure, blocking, camera movement, shot size/FOV step, light, color, atmosphere, physics, audio, cuts, timing, tags for video, locks | `shotwriter` | Own it |

If a topic sits in another skill's row, Shotwriter's files carry **at most a one-line pointer**, never a second copy.

## Hand-off rules

### `sequencing`
- Run it first for multi-beat pieces, flat prompts, or prompt chains. Its beats and end-of-beat visible state changes become the **`SHOT 1:`, `SHOT 2:`… shot list and each shot's `END STATE:`**.
- Keep its Story Goal / Value Shift Arc summary in the **delivery header** (plain text above the code block), never inside the generator prompt. Its bracket tags (`[TAG: Obstacle (local)]`) stay out of the prompt body.
- Its causal anchor between prompts becomes one generation's closing `END STATE:` → the next generation's opening `SHOT 1:` state (`timing-and-continuity.md`).
- It conforms to Shotwriter's format: pass Shotwriter's 8-section schema and word ceiling so it injects beats *into* `SHOT 1:` … `SHOT n:`.
- If the word ceiling is tight, trim atmospheric texture and secondary visual flourish before trimming the cause→effect turn it designed.
- For auditing an existing chain, route to `sequencing`; Shotwriter only re-renders the repaired beats.

### `acting`
- Run `acting`'s Ladder (`SCENE DIRECTION`, `MOTIVE`, `GOAL`, `OBSTACLE`, `TACTIC`, `MOMENT TO MOMENT`, `PERFORMANCE CONTINUITY`) internally as normal, then **compile each visible character's (and silent listener's) performance directly into the `PERFORMANCE:` line right below each `SHOT n:`**. Do **not** output separate `ACTING TASK` header blocks above `SHOT 1:`.
- Inside `PERFORMANCE:`, state each character's unspoken **intention/tactic aimed at a visible target**, **physical attitude** (posture, weight, what hands/props do), and **living eye-work / natural facial readiness** (keyed by timestamps or spoken words when multi-beat within a shot). Place shared breath/blink/gaze continuity in `PERFORMANCE:` or `LOCKS:`.
- Keep bare emotion adverbs (`sadly`, `angrily`, `nervously`) and stiff facial-muscle puppetry (`brows lift`, `eyes widen`, `lips quiver`, `tears well`, `stares into space`) out of both `SHOT n:` and `PERFORMANCE:`. Strip those from user-supplied text before compiling `PERFORMANCE:`.
- Acting's scope excludes camera, lens, lighting, wardrobe and sound; those live in `CHARACTERS:`, `VISUAL LOOK:`, `SHOT n:`, and `SOUND:`.

### `anamorphic`
- Take only its **video-applicable optical and photochemical evidence**:
  - Into `VISUAL LOOK:`: film stock/look (named stocks like `Kodak Vision3 250D / 500T` or `anamorphic`'s `daylight-balanced 250-speed / tungsten-balanced 500-speed` wording), grain, contrast, highlight/shadow bloom, and `1/48s` motion blur / ND highlight control.
  - Into `SHOT n:`: focal geometry in FOV degrees + `"lens locked for the whole shot"` (and `"locked squeeze ratio, minimal focus breathing"` on rack focus), named focus anchor + camera distance + layer falloff, vertical oval bokeh on named highlights, and motivated horizontal streak flare matching the light source's color.
- Drop still-image pieces that do not belong in video: `"Cinematic film still."`, `"Clean environment plate, no characters."`, still-only mm focal lengths (`24mm`/`35mm film` labels), and any composition/physics/realism phrases already owned by Shotwriter.
- Its FOV values win over Shotwriter's step table (for example `57°` for a 40 mm).
- Shotwriter still owns camera **movement**, shot size and blocking; if `anamorphic` sets a static camera anchor, start from that anchor and add video movement in `SHOT n:`.
- Aspect ratio: set `2.39:1` in the tool; write `Aspect ratio 2.39:1.` in `LOCKS:` only if the tool has no aspect control.
- *(Standalone use: `anamorphic` also runs standalone for non-character-sheet cinematic still-image prompts and lens/optics advice; Shotwriter routes still-image requests there.)*

### `fighting`
- Call it for any combat. Put `FIRST FRAME STANCE` geometry at the start of `SHOT 1:`, timed beats in `SHOT 1:`, `SHOT 2:`… (honoring its `CAMERA NOTE` for framing/FOV), reaction physics inside `SHOT n:` and `LOCKS:`, and `IMPACT SOUNDS` in `SOUND:`.
- Keep its `FIGHT STYLE LOCK` verbatim at the end of `LOCKS:` (before closing exclusions like `no subtitles`), identical wording wherever repeated. Do not add martial-arts terms, negation lists, windups or extra moves of your own.
- Fighters' minds (focus, fear, resolve, targets) come from `acting` into `PERFORMANCE:`; `fighting` writes no emotion.
- Shot count: one exchange per shot; cut on the pauses `fighting` writes.

### `fidicast` (standalone, upstream)
- Its output is an **image prompt** for a character sheet, made upstream. Never paste it into a video generator.
- Tag the finished sheet inside `CHARACTERS:` with a minimal role + apparent-age lock (`@tag is Name, in his early 30s — face, hair, build and outfit; 100% matches the reference`) and put `"reference sheet layout, neutral backdrop, and pose are not inherited"` in `LOCKS:`. Do not repeat facial features (such as hairline or beard details) or outfit specs in prose.
- A three-panel sheet is a reference, not a first frame; crop its close-up panel when a single-face start frame is needed.
- When a sheet exists, wardrobe comes from the sheet and `CHARACTERS:` / `LOCKS:` states only scene-specific changes or carried condition (wet, torn, mud-splattered).
- Outfit, hair or face changes mean going back to `fidicast` for a new sheet, not editing identity in the video prompt.

## When a companion is absent

Do the minimum, plainly, and note it in one line in the delivery header:
- **No `sequencing`**: pace by the shot's purpose and end every shot on one visible state change; do not build dramatic theory here.
- **No `acting`**: give concrete physical business aimed at a visible target (a hand, an object, a partner); no emotion labels.
- **No `anamorphic`**: describe the lens look in ordinary terms (field of view, depth of field, highlight shape) from `camera-and-light.md`.
- **No `fighting`**: concrete limbs, targets and one visible reaction per strike, two to four beats, a stated winner.
- **No `fidicast`**: use the user's own reference images, or describe identity briefly in words, once.

## Precedence and conflicts

1. The user's explicit text or constraints.
2. Hard model limits (duration, inputs, references, aspect options); re-plan content instead.
3. The owning skill, for its own topic.
4. Shotwriter, for format, order, wrapper and everything outside the four domains.

| Conflict | Resolution |
| :--- | :--- |
| `sequencing` output is a multi-prompt chain, generator takes one prompt | Render each beat as its own sealed 8-section prompt, chained by closing `END STATE:` → next `SHOT 1:` |
| User gives `@tags`, generator tag support is unknown/tagless | Use prose roles inside `CHARACTERS:` and `ENVIRONMENT:`; list the `@tags` and attach order in the delivery header with a swap note so a tagless tool does not render raw `@tags` as text |
| `anamorphic` writes aspect in text; `fidicast` never does | Tool setting first; write `Aspect ratio 2.39:1.` in `LOCKS:` only if the tool lacks that aspect control |
| Shotwriter's FOV steps vs. `anamorphic`'s values | `anamorphic` wins when active |
| Image skills end with short exclusions (`No text, no watermark`) | Put brief exclusions at the end of `LOCKS:` (`no subtitles, no on-screen text, no watermarks, no logos`) |
| Companion outputs `ACTING TASK` / `FIGHT CHOREOGRAPHY` blocks | Compile `acting` into each shot's `PERFORMANCE:` line; slot `fighting` into `SHOT n:` / `LOCKS:` / `SOUND:`; preserve every word of content without adding standalone wrapper headers |
| Handheld camera move vs. locked-lens look | Resolve by the shot's purpose and note what changed; never delete a companion's content silently |

## Compose pass

1. List active companions and any content the user already supplied for each slot.
2. Order: `sequencing` beats → user/`fidicast` assets → `fighting` beats (if combat) → `acting` ladder → `anamorphic` look → assemble into Shotwriter's 8-section template (`GENERAL STYLE:` → `CHARACTERS:` → `ENVIRONMENT:` → `VISUAL LOOK:` → `SHOT n:` / `PERFORMANCE:` → `LOCKS:` → `SOUND:`).
3. Each topic has **one owner and appears once** in the prompt. Scan the draft for duplicates (a lens detail written twice, acting cues leaking into `SHOT n:`).
4. Re-read as a viewer for contradictions between slots.
5. Run `scripts/lint_prompt.py`.

## Standalone skills

These four specialist skills have their own standalone workflow and never compose inside Shotwriter (`shotwriter` routes to them and stops, except where noted). In addition, Shotwriter's four companions (`sequencing`, `acting`, `anamorphic`, `fighting`) can also run standalone when the user explicitly wants only that isolated task (chain audit/beat structure, fixing dead/robotic acting in a pasted prompt, still-image prompt/lens advice, or pure fight choreography beats).

| Skill | Route when | Relationship to Shotwriter |
| :--- | :--- | :--- |
| `storybuilder` | User has no idea yet, or wants a vague idea developed into a story/script | Uses `sequencing` internally during beat development, delivers a pure production script, and hands off back to Shotwriter (or via `fidicast`/`characterperformance` first if the user wants character sheets before scene prompts) |
| `fidicast` | User asks for a character sheet / turnaround image prompt | Delivers an image prompt. The finished sheet later becomes a Shotwriter reference (role lock above) |
| `characterperformance` | User supplies an image character sheet, photos (person, animal, character), or description and wants a 3–6 s video character sheet (three-panel fidicast layout, extreme close-up face, front body with gray circle, back body) capturing acting, style and voice | Standalone from Shotwriter, **calls `acting`**. The finished 3–6 s clip becomes a `@Video` performance/voice/style reference in Shotwriter for full scenes |
| `videoedit` | User asks to transfer motion or camera from a video, or swap an object/subject in a video | Self-contained; Shotwriter does not write edit prompts |

If the request mixes paths (a story, then character sheets, then clips), take them in that order, one standalone skill per step, and tell the user the next step.

## Other skills

Any skill outside this set that supplies content for a slot follows the same rule: preserve its content, slot it into Shotwriter's canonical format, and keep its domain out of Shotwriter's other sections. If a request explicitly demands a completely different downstream format (e.g., `videoedit` or `characterperformance`), route to that standalone skill instead.
