# AGENTS.md — Prompt-Writing Skill Pack Operating Guide

This workspace contains nine specialized AI prompt-writing skills designed to work together cleanly for images, video scenes, stories/scripts, character sheets, fight choreography, acting direction, optics, and video editing.

## 1. Core Operating Rules (Apply to Every Request)

- **Output prompts/scripts as chat text — never files or media:** These skills write copy-pasteable prompts (inside fenced code blocks) and production scripts (`storybuilder`, plain text). The agent **does not generate images or videos** and **must not create, save, or attach** `.txt`, `.md`, image, or video files unless the user explicitly asks.
- **No media generation unless requested:** The user takes the prompt to their AI image/video generator (or asks the agent to submit it there).
- **Linters are internal self-checks only:** Run bundled Python linters via `--stdin` / `-` (never leave prompt files behind). If no shell is available, check manually against the skill's checklist.
- **Language rule:** Converse with the user in their language. Write prompts in **English**, keeping spoken dialogue verbatim in the character's spoken language inside double quotes with **no `[bracketed]` tags** inside dialogue.
- **Never stall on vague inputs or missing details:** Users often give a vague phrase, an image, or a video. Infer sensible, low-cost defaults, state them in the delivery header, and ask **at most 2–3 concise questions** only where a generator would otherwise guess wrong (e.g., first frame, who wins, target generator/duration, or mouth state).

---

## 2. Skill Architecture Overview

The pack has **one master orchestrator**, **four dual-mode companions**, and **four standalone specialists**:

```text
[User has no story yet]
   storybuilder ──(calls internally in Stages 4–5)──▶ sequencing
        │
        ▼  delivers pure Production Script (TITLE: .. FADE OUT.)
        ├──▶ (optional first) fidicast (3-panel image sheet)
        │         └──▶ (optional) characterperformance (3-panel 3–6s video sheet, calls acting)
        └──▶ shotwriter (MASTER video-prompt skill)
                  ├── sequencing   (dramatic spine, beats, causal anchors)
                  ├── fighting     (JKD, Wing Chun, boxing, MMA, sword beats + lock)
                  ├── acting       (ACTING TASK blocks, motive/obstacle/target eye-work)
                  └── anamorphic   (FOV, T-stop falloff, vertical oval bokeh, flares, grain)

[Isolated editing workflow]
   videoedit ──(standalone)──▶ Forms 1–3 (motion/camera transfer) or Form 4 (subject/object swap)
```

### The Master Skill
- **[shotwriter/SKILL.md](shotwriter/SKILL.md)** — **MASTER skill and entry point for AI video prompts.** Owns prompt structure/layer order, blocking, first frame, camera movement, FOV steps, Kelvin lighting, physics, audio, timing/cuts, asset `@tags`, positive locks, model wrapper (labeled layers / prose / bracket camera), and final lint. Automatically loads and composes whichever companions (`sequencing`, `acting`, `anamorphic`, `fighting`) apply, following [shotwriter/references/companion-skills.md](shotwriter/references/companion-skills.md).

### Dual-Mode Companions (Called by `shotwriter`, Also Work Alone for Isolated Tasks)
| Skill | When `shotwriter` calls it | When it runs **standalone** |
| :--- | :--- | :--- |
| **[sequencing/SKILL.md](sequencing/SKILL.md)** | Multi-beat scenes, story moments, flat/vague video ideas, prompt chains (`Goal → Obstacle → Tactic → Reversal → Value Shift` + causal anchors). *(Also called internally by `storybuilder` in Stages 4–5.)* | Auditing a pasted prompt chain/storyboard/script (`AUDIT`), mapping dramatic beat structure, or screenplay-beat rewrites. |
| **[acting/SKILL.md](acting/SKILL.md)** | Any visible character (including silent listeners) needing alive eyes, subtext, dialogue delivery, or reaction (`ACTING TASK` blocks above the timeline). *(Also called by `characterperformance`.)* | Fixing dead/robotic/stiff characters in an existing prompt (*"make her look less robotic"*), writing `ACTING TASK` blocks, or directing performance only. |
| **[anamorphic/SKILL.md](anamorphic/SKILL.md)** | Any video shot wanting a cinematic/anamorphic lens look (slotted as FOV°, aperture falloff, vertical oval bokeh, streak flares, focus anchor, grain into `OPTICS`/`STYLE`; still-only phrases dropped). | **Cinematic still-image prompts** (`2.39:1` location plates, film-still portraits — the pack's only skill for non-character-sheet image prompts), lens/T-stop advice, or standalone lens snippets. |
| **[fighting/SKILL.md](fighting/SKILL.md)** | Any combat scene: JKD (default), Wing Chun, boxing, MMA, or sword (`FIGHT CHOREOGRAPHY` beats, body geometry, reactions, impact sounds, closing `FIGHT STYLE LOCK`). | Pure fight choreography beat breakdowns, move lookups, or repairing combat mechanics in an existing prompt. |

### Standalone Specialist Skills (Never Composed Inside `shotwriter`)
| Skill | Strict Purpose | Relationship to Other Skills |
| :--- | :--- | :--- |
| **[storybuilder/SKILL.md](storybuilder/SKILL.md)** | Stage 0 story development when the user has **no idea yet** or wants a rough idea developed through a structured interview. | Calls `sequencing` internally during Stages 4–5 to validate dramatic causality; outputs a pure script (`TITLE:` to `FADE OUT.`); then hands off to `shotwriter` (or offers `fidicast` / `characterperformance` first if character sheets are needed). |
| **[fidicast/SKILL.md](fidicast/SKILL.md)** | Image prompts for 3-panel character sheets, turnarounds, face locks, and outfit/hair swaps from photos/images (people, animals, characters, outfits) or text alone (neutral gray backdrop, left close-up portrait = only front face, center front body with gray circle over head, right back body; set `16:9` in tool). Never calls `acting`. | Output is an **image prompt** (never paste into a video generator). Finished sheets become `@Image` references in `shotwriter` or input to `characterperformance`. |
| **[characterperformance/SKILL.md](characterperformance/SKILL.md)** | **3–6s video character sheet** prompts in the `fidicast` 3-panel layout (left extreme close-up face = most prominent & only front face; center front body with moving gray circle over head; right back body mirroring the same motion on a shared timeline) from a ready sheet, photos/images (people, animals, characters), or description, plus optional audio/motion ref. Captures voice, mannerisms, signature gesture, acting, and animation style. | Works standalone from `shotwriter`; **calls `acting`** in Step 3b for motive, goal, obstacle, and target-directed eye-work (zero brow/smirk puppetry). Use `--silent` in its linter for non-speaking clips/animals. Finished clip teaches AI video generators how the character performs. |
| **[videoedit/SKILL.md](videoedit/SKILL.md)** | Prompts strictly for **editing an existing video**: transferring body/camera motion (Forms 1–3) or swapping subjects/objects inside a clip (Form 4). | Isolated from `shotwriter` and companions. Evaluates the **Environment Decision** first (Forms 1–3 rebuild location/light; Form 4 locks original room, light, camera, and unswapped people). |

---

## 3. Master Routing Decision Table

| User Request / Input | Load These Skills | Key Behavior |
| :--- | :--- | :--- |
| General or vague video prompt (*"cool neon rain chase"*) | **`shotwriter`** → calls `sequencing` (+ `acting`, `anamorphic` if relevant) | Infer defaults, tighten dramatic spine, compose layers, lint. |
| Fight / duel / boxing / MMA / sword video prompt | **`shotwriter`** → calls `fighting` + `acting` (+ `sequencing`, `anamorphic`) | Pick discipline in `fighting`, translate to geometry (no jargon), end with `FIGHT STYLE LOCK`. |
| Dialogue, emotional beat, or reaction video prompt | **`shotwriter`** → calls `acting` (+ `sequencing`, `anamorphic`) | Place `ACTING TASK` blocks above the timeline; zero facial-muscle puppetry. |
| Cinematic / anamorphic video prompt | **`shotwriter`** → calls `anamorphic` (+ `acting`/`sequencing`) | Use FOV degrees + `"lens locked for the whole shot"`, drop still-only `Cinematic film still.` wording. |
| Cinematic still-image prompt / location plate / lens advice | **`anamorphic`** (alone) | Output Section 7 still-image format (`Aspect ratio 2.39:1.`) or optical advice. |
| Fix dead/robotic acting in a pasted prompt | **`acting`** (alone) | Strip emotion adverbs/brow-mouth cues; insert `ACTING TASK` blocks above timeline. |
| Audit a pasted prompt chain, storyboard, or script | **`sequencing`** (alone) | Run `AUDIT` (`CHAIN CHECK`, weakest point, `WHAT IF...` tiers). |
| Pure fight choreography breakdown / move list | **`fighting`** (alone) | Read discipline ref + [fighting/references/moves-catalog.md](fighting/references/moves-catalog.md); output geometry beats. |
| *"I have no idea yet"* / *"Help me build a story/film/ad"* | **`storybuilder`** → calls `sequencing` → hands off to `shotwriter` / sheets | Interview stage by stage, lock Story Plan via `sequencing`, deliver pure script, then hand off. |
| Character sheet image / turnaround / outfit swap | **`fidicast`** (alone) | Output 3-block image prompt; suggest `characterperformance` or `shotwriter` next if relevant. |
| 3–6s video character sheet (performance/voice/style reference) | **`characterperformance`** → calls `acting` | Fixed 3-panel gray-backdrop video layout, locked-off camera, `b/p/m` lip-sync, `acting` gaze/body tactics. |
| Transfer motion/camera from a video, or swap person/object in a video | **`videoedit`** (alone) | Pick Form 1–4 (Environment Decision first), enforce Mouth Lock & Form 4 Scene Lock, validate. |

---

## 4. Reference & Media Input Routing

When the user attaches images, videos, or audio alongside text:

- **Person, animal, character, or outfit photo(s) (or existing sheet) + request for an image character sheet / outfit edit** → **`fidicast`** (never calls `acting`).
- **Image reference for a scene** (character, location, product, style, or start frame) → **`shotwriter`**. Tag in `ACTIVE REFERENCES` by role (`@tag = what it defines...`) and do not re-describe traits already visible in the image. Never use a 3-panel character sheet directly as a first frame (crop its portrait panel if a single-face start frame is needed).
- **Image character sheet, photo(s) (person, animal, character), or description** + request for a **3–6s video character sheet / performance reference** → **`characterperformance`** (calls `acting`; use `--silent` in its linter for non-speaking clips or animals).
- **Finished 3–6s video character sheet (from `characterperformance`) + request for a new scene video** → **`shotwriter`**. Tag it in `ACTIVE REFERENCES` as that character's performance, voice, and animation-style reference (alongside any `fidicast` image sheet for identity)—do not route this to `videoedit`.
- **Driving/source video** + request to **copy motion, copy camera, or swap an object/subject inside the video** → **`videoedit`** (strictly isolated—overrides any video-editing mention in `shotwriter`).
  - **Environment stays** (*"swap the guy for my character"*, *"put my bottle in her hand"*): **Form 4** (lock original room, camera, lighting, grade, and unswapped people).
  - **Environment changes** (*"same moves in a jungle"*): **Forms 1–3** (describe motion only; rebuild subjects/world/light).
  - **Ambiguous** (*"put my character in this video"*): ask one short question (keep room vs. rebuild scene); default to keeping the room when the user says *swap*, *replace*, or *put in*.
  - If the agent cannot view video frames directly, ask for a timestamped motion summary, performer count, and mouth state, and note what could not be verified.
- **Reference video used purely for mood/pacing inspiration** (or `extend/continue` / single-frame `@Image` element patch on a generated take) → **`shotwriter`** (translate mood/pacing into visible light, camera rhythm, and physical action).
- **Reference video of a character's gait/mannerisms** for a 3–6s video sheet → **`characterperformance`** (extract movement/mannerisms in prose; do not copy setting).
- **Attached voice/audio clip** for a 3–6s video sheet → **`characterperformance`** (external voice-sync mode: attached recording is sole audio source; zero extra dialogue/music/foley).

---

## 5. Non-Negotiable Cross-Skill Rules & Conflict Resolution

1. **Ownership & Compose Order (`shotwriter`):**
   - Precedence: `1. User's explicit constraints` > `2. Hard model limits` > `3. Owning companion skill` > `4. Shotwriter` (format, wrapper, layer order).
   - Compose order: `sequencing` beats → `fidicast`/user assets → `fighting` beats → `acting` blocks → `anamorphic` optics/grain → `shotwriter` assembly.
   - Each detail appears **once, in its owning layer** (no duplicate lens specs or identity prose fighting `@tags`).
2. **Acting vs. Surface Muscle Puppetry (`acting`, `shotwriter`, `characterperformance`):**
   - **Never** write emotion labels (`sadly`, `angrily`, `nervously`) or facial choreography (`brows lift`, `eyebrows cock`, `smirk`, `eyes widen`, `lips quiver`, `tears well`, `bright catchlights`, `stares into space`).
   - Direct the **mental pursuit** (`MOTIVE`, `GOAL`, `OBSTACLE`, `TACTIC` aimed at a visible target) plus grounded breath, posture, weight, and hand/prop channels. Keep explicit `b/p/m` closed-lip seals and unobstructed-mouth rules solely for speech lip-sync in `characterperformance` (and use `videoedit`'s Mouth Lock strictly inside video edits).
3. **Positive Phrasing & Measurable Physics:**
   - State the target state (`"stays upright, feet planted"`, `"every kick stays below belt height"`) instead of negation walls (named forbidden tokens get rendered). Brief closing exclusions (e.g., no subtitles/text/watermarks/logos) or dedicated UI negative fields are the only exceptions.
   - Use measurable units (`km/h`, `%` or meters for fog/haze, `Kelvin` for white balance, `FOV°` in video, human-height scale).
4. **Fighting Discipline Rules (`fighting`):**
   - Keep martial-arts terminology (`bai-jong`, `pak sao`, `jeet tek`, etc.) **out** of prompt bodies—use body geometry, limbs, trajectories, targets, and opponent physical reactions, plus impact sounds in `AUDIO`.
   - Disciplines supported: **JKD** (default for realistic street fights), **Wing Chun**, **Boxing**, **MMA**, and **Sword**. Always end fight prompts with the discipline's exact `FIGHT STYLE LOCK`.
5. **Script Hygiene (`storybuilder`):**
   - Keep `TITLE:` through `FADE OUT.` 100% free of camera/FOV/lens jargon, `ACTING TASK` blocks, `@tags`, `[TAG:]` sequencing markup, aspect ratios, facial choreography, or brand/model/director/IP names. Apply `sequencing` internally during Stages 4–5, and place the handoff to `shotwriter` (or `fidicast`/`characterperformance`) *after* `FADE OUT.`.
6. **Sealed Video Prompts (`shotwriter`) & `videoedit` Boundary:**
   - Video generators have zero memory between shots. Never write `"as before"`, `"continues from previous"`, or scene numbers inside a prompt. Chain separate generations strictly through `END STATE` → matching `FIRST FRAME`.
   - Any motion/camera transfer or subject/object swap on an existing video goes strictly to **`videoedit`**—never handle swaps/motion transfer inside `shotwriter`. (`shotwriter` only uses reference videos as mood/pacing inspiration, `extend/continue`, or finished `characterperformance` video character sheets tagged in `ACTIVE REFERENCES`.)

---

## 6. Skill Directory & Internal Self-Check Linters

Run linters via stdin/pipe during drafting (never leave temp prompt files in the workspace):

| Skill | Key Files | Internal Linter Command (via stdin) |
| :--- | :--- | :--- |
| `shotwriter` | `SKILL.md`, `references/companion-skills.md`, `camera-and-light.md`, `timing-and-continuity.md`, `assets-and-references.md`, `generator-adaptation.md`, `seedance-higgsfield.md`, `troubleshooting.md`, `examples/prompt-examples.md` | `python3 shotwriter/scripts/lint_prompt.py - --duration <sec> [--max-words <n>]` |
| `characterperformance` | `SKILL.md`, `references/acting-and-speech-direction.md`, `style-camera-and-lighting.md`, `troubleshooting-and-adapters.md`, `examples/prompt-examples.md` | `python3 characterperformance/scripts/lint_prompt.py --duration <3-6> --style <photoreal\|2d\|3d\|other> [--external-audio\|--silent] --stdin` |
| `videoedit` | `SKILL.md`, `references/model-adapters.md`, `prompt-blocks.md`, `camera-physics-and-repair.md`, `examples/worked-prompts.md` | `python3 videoedit/scripts/validate_prompt.py --model <model> --form <1\|2\|3\|4> --mouth <closed\|exact\|match\|preserve> -` |
| `storybuilder` | `SKILL.md`, `references/interview-playbook.md`, `script-format-and-handoff.md`, `examples/sample-interview-and-script.md` | `python3 storybuilder/scripts/lint_script.py --stdin` *(pass pure `TITLE:`..`FADE OUT.` text only)* |
| `acting` | `SKILL.md`, `references/directing-patterns.md`, `examples/acting-task-examples.md` | *(Manual Pre-Output Audit in `SKILL.md`)* |
| `sequencing` | `SKILL.md`, `references/prompt-translation-guide.md`, `engine-edge-cases.md`, `examples/sequence-build-and-audit.md` | *(Manual 5 Sequence Validation Gates in `SKILL.md`)* |
| `anamorphic` | `SKILL.md`, `references/aperture-and-optics.md`, `examples/prompt-examples.md` | *(Manual Pre-Output Verification in `SKILL.md`)* |
| `fighting` | `SKILL.md`, `references/jkd-core.md`, `choreography-patterns.md`, `moves-catalog.md`, `techniques.md`, `boxing.md`, `mma.md`, `sword.md`, `references/styles/wing-chun.md` | *(Manual Universal + Discipline checklists)* |
| `fidicast` | `SKILL.md`, `references/sheet-layouts.md`, `render-styles.md`, `upstream-stations.md`, `examples/character-sheet-prompts.md` | *(Manual Delivery Workflow + troubleshooting table)* |
