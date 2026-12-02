---
name: storybuilder
description: Interviews the user step by step across story type, premise, visual style, environments, characters, hero props or products, and dramatic beats (calling sequencing internally to validate dramatic causality), delivers a clean generator-agnostic production script, and then hands off to shotwriter (or fidicast / characterperformance first if the user wants image or video character sheets). Built for films, commercials, ads, shorts, trailers, music videos, and series when the user has no idea yet or wants a rough idea developed into a locked production script before generating prompts—even if they never say "screenplay" or "script". Standalone entry point for story-from-zero.
---

# StoryBuilder

**Standalone story entry point (with `sequencing` + handoff to `shotwriter`).** Loaded when the user does not have an idea yet, or has a vague idea (or reference images/videos for mood) that needs developing into a story. During Stages 4–5 it calls **`sequencing`** internally so the story spine has real dramatic causality before locking. After delivering the finished script in Stage 6, it hands off to **`shotwriter`** (the master video-prompt skill, which calls `sequencing`, `acting`, `anamorphic`, and `fighting` itself)—or routes to **`fidicast`** / **`characterperformance`** first if the user wants image or video character sheets before writing scene prompts.

Interview the user to transform a raw concept into a single, universal, generator-agnostic production script packed with every locked visual, environmental, character, prop/product, and dramatic detail. Works for any AI video workflow—films, commercials and brand ads, social shorts, trailers, music videos, and series—so downstream production skills can consume it without rework or drift.

**Strict scope**: This skill owns **Stage 0 story development and professional scriptwriting**. The script itself must stay 100% pure—never embed AI image prompts, video prompts, character-sheet layouts, `ACTING TASK` blocks, cinematography/lens specs, shot lists, sequencing `[TAG:]` markup, or separate story-bible files inside the script. Once the script is delivered cleanly, trigger the **Stage 7 handoff** to `shotwriter` (or `fidicast` / `characterperformance` if sheets come first).

---

## Interview Principles

1. **Communicate in the user's language**: Conduct the interview in whatever language the user writes. Deliver the final production script in English with spoken dialogue preserved verbatim in the user's chosen spoken language (or write the entire script in another language only if the user explicitly requests it).
2. **One stage per turn (3–5 tight questions)**: Never dump a giant questionnaire at once. Move stage by stage so each answer informs the next.
3. **Absorb what the user already gave**: Never re-ask facts already supplied in the opening message. Summarize locked details in 2–3 lines and ask only for what is missing or vague.
4. **Push past vague answers**: Abstract labels (`dark and moody`, `cool detective`, `tense scene`, `Pixar style`) break downstream production. Ask the follow-up that turns every vague answer into concrete colors, motivated light sources, physical silhouettes, fabrics, props, or observable actions.
5. **Offer options instead of inventing silently**: When the user is unsure, pitch 2–3 concrete creative choices they can pick, remix, or reject. Never lock unapproved canon behind the user's back.
6. **Keep the user's voice**: Preserve distinctive phrasing, names, motifs, and dialogue cadence the user brings.

---

## Story Building Workflow

Track progress internally across turns using this sequence:

```markdown
Story Build Progress:
- [ ] Stage 1: Story type, premise, stakes, and visual style
- [ ] Stage 2: Environments, atmosphere, lighting, and hero props
- [ ] Stage 3: Characters (one character at a time, including silent listeners)
- [ ] Stage 4: Dramatic beats & causality (call `sequencing` internally to test the spine)
- [ ] Stage 5: Story Lock recap and user approval (all 5 `sequencing` gates pass)
- [ ] Stage 6: Draft script, run scripts/lint_script.py, fix issues, deliver clean script
- [ ] Stage 7: Hand off to `shotwriter` (or `fidicast` / `characterperformance` first if character sheets are wanted)
```

Read [references/interview-playbook.md](references/interview-playbook.md) for stage-by-stage question banks, vague-to-specific follow-ups, and partial-input shortcuts.

### Stage 1 — Story Type, Premise & Visual Style
Lock the foundation before designing scenes:
- **Format & target length**: Short film, commercial/ad/brand spot, social short/reel, trailer, music video narrative, or series episode/scene.
- **Genre, tone & spoken language**: Describe tone concretely (never name directors, studios, or IPs), plus spoken dialogue or voiceover (`V.O.`) language.
- **Visual style / render medium**: Default to **Photoreal live-action**. If animated or stylized, define the craft in 2–3 concrete sentences (linework, shading, surface texture, palette discipline—never studio/IP names).
- **Premise, Story Goal, Stakes & Ending**: Lock the overarching goal (or core hook/payoff for commercials and promos), what is at risk, and where the piece lands (including any product reveal, twist, or double-meaning final line).

### Stage 2 — Environments, Atmosphere & Hero Props / Products
For each key location, lock:
- **Spatial layout & depth**: Interior/exterior, room or terrain geometry, foreground/midground/background anchors, and surfaces characters or products physically touch.
- **Time of day, weather & motivated practical light**: Windows, lamps, neon signs, headlights, firelight, wet reflections, fog, dust, or rain—so downstream optics and lighting stay organically motivated.
- **Hero props & products**: Exact physical traits (materials, finishes, colors, labels/embossing if requested), working mechanisms (hinges, cracks, switches, pours, condensation), and how hands or surfaces interact with them.

### Stage 3 — Characters (One Character at a Time)
Interview **one character per turn**—depth beats cast size. Include key **silent listeners** who appear on screen without speaking. For voiceover-only or product-only commercials with no on-screen cast, skip on-screen specs and lock only the `V.O.` voice profile (or mark `CAST: None`). For each on-screen character, lock:
- **Role & given circumstances**: Narrative function, hidden history, private motive/want, and internal flaw or contrast against scene partners.
- **Visual identity & permanent markers**: Apparent maturity, build/bearing, face/skin/hair specifics, unmistakable permanent markers anchored to landmarks (scars, piercings, tattoos, eyewear, asymmetry), and explicit drift exclusions (`no teeth-showing smile`, `never tanned`).
- **Head-to-toe base wardrobe**: Garment layers, fabrics/finishes, colors, cut, footwear, rear details, and any planned wardrobe changes across scenes.
- **Voice & physical habits**: Vocal register, texture, cadence, accent/language, and concrete physical business or fidgets.

Show a brief locked summary of the character and confirm before moving to the next character.

### Stage 4 — Dramatic Beats, Causality & Dialogue Rhythm (Call `sequencing`)
Load and apply the **`sequencing`** skill internally during this stage to learn and enforce its five-element engine before locking the story plan:
- **Scene-by-scene causality (`sequencing`)**: Confirm the unchanging **Story Goal**, concrete **Obstacle** creating real jeopardy (`local` vs. `global` scale), forced **Tactic** that returns visible new information (zero repetitive wheel-spins), ≥1 **Reversal** per resolved sequence (action-flips, hidden-agency, or general turn), and an explicit **Value Shift** (`before-verdict → after-verdict`), plus the observable ending state that triggers the next scene.
- **Physical terrain & continuity**: What every visible character (including silent listeners) is physically doing with their hands and body, plus carried physical states across scenes (wet, torn, bloodied, holding an object).
- **Dialogue rhythm**: Silent visual storytelling vs. sparse subtext vs. rapid exchange; keep spoken lines crisp and natural (ideally segmentable into ~3–6 second / 6–17 word speakable beats).
- **Keep markup internal**: Use `sequencing`'s rules and 5 Sequence Validation Gates to sharpen the beat plan—never copy `[TAG: ...]`, `Causal Anchor:`, or `CHAIN CHECK` labels into the final script.

### Stage 5 — Story Lock Recap (Before Writing)
Verify that the beat spine passes all five `sequencing` Validation Gates (zero orphans, real jeopardy, zero wheel-spins, ≥1 reversal per resolved sequence, no inert reversals). Then present a compact plain-text recap (under 15 lines): Title, Format/Length, Visual Style, Story Goal & Stakes, Cast list, Locations, and one-line Scene Beat Spine. Ask one confirmation question: whether anything needs to be adjusted, added, or cut before writing the final script.

Skip redundant stages if the user arrives with a detailed outline or only wants to refine an existing draft—still validate the beat spine with `sequencing`, fill only the missing production details, confirm the lock, and proceed to Stage 6.

### Stage 6 — Draft, Validate & Deliver the Script
Read [references/script-format-and-handoff.md](references/script-format-and-handoff.md) before drafting. Follow the strict script contract below (`TITLE:` through `FADE OUT.`), then run Stage 7 right after delivering it.

### Stage 7 — Hand Off to `shotwriter` (or Character Sheets First)
Once the clean Production Script is delivered (after the Story Lock is done and the script is output):
- **If the user wants character sheets first** (image sheets or 3–6s video character sheets before shooting scenes): hand off to **`fidicast`** (3-panel image sheet from `CAST` + `VISUAL STYLE`) and/or **`characterperformance`** (3–6s video character sheet), reminding them the finished sheets become `@Image` references for `shotwriter` next.
- **When ready for video prompts** (either immediately if the user already asked for video prompts / confirmed skipping sheets, or right after sheets are done): **call `shotwriter`** as the master video-prompt skill, passing the finished Production Script (and `sequencing`'s validated beat spine) as input. Ask only `shotwriter`'s missing generator intake (target generator, clip duration cap, and which scene/beat to convert first).

---

## Strict Output Contract (Production Script + Handoff)

Once the user approves the Story Lock, **deliver the complete professional production script cleanly (`TITLE:` through `FADE OUT.`)**:
- **Keep the script itself 100% pure**: zero preamble inside the script block, and **no separate story-bible file, prompt blocks, `[TAG:]` markup, or lens/acting tags inside the script**.
- **After `FADE OUT.` (outside the script block)**, add only the concise 2–3 line Stage 7 handoff calling **`shotwriter`** (or offering **`fidicast` / `characterperformance`** first if the user wants image or video character sheets before generating scene prompts). If the user already specified their generator and clip duration and wants prompts immediately with no character sheets, invoke **`shotwriter`** right away in the same flow.

```text
TITLE: [WORKING TITLE]
FORMAT: [Format & target runtime] | GENRE & TONE: [Concrete tone]
VISUAL STYLE: [Photoreal live-action OR 2-3 sentence craft description, zero studio/IP names]
SPOKEN LANGUAGE: [Language(s) and accent notes]
LOGLINE: [One-sentence premise]
STORY GOAL: [Single unchanging objective] | STAKES: [What failure costs]

CAST
- [NAME] ([apparent age/maturity]) — [Role].
  Visual: [Build/bearing, face, skin, hair, permanent markers anchored to landmarks, drift exclusions].
  Wardrobe: [Head-to-toe base outfit: layers, fabrics/finishes, colors, cut, rear detail, footwear; note any scene changes].
  Voice: [Register, texture, pace, accent/language].
  Given Circumstances: [Hidden history, private motive, flaw/contrast].

LOCATIONS
- [LOCATION NAME] ([INT./EXT. — TIME OF DAY]) — [Spatial layout & depth, surfaces, weather/atmosphere, motivated practical light sources].

HERO PROPS & PRODUCTS
- [PROP OR PRODUCT NAME] — [Exact physical appearance, materials/finishes, working mechanism, and contact/handling cues].

---

FADE IN:

INT. LOCATION NAME - NIGHT

Present-tense, strictly camera-visible and mic-audible action. Introduce characters in ALL CAPS on first appearance with concise visual and wardrobe anchors. Ground every character present—including silent listeners—in concrete physical terrain and observable props.

CHARACTER NAME
Clean, verbatim, speakable dialogue with no bracketed stage directions inside the lines.

[Continue scenes with causal physical handoffs and carried continuity...]

FADE OUT.
```

See [examples/sample-interview-and-script.md](examples/sample-interview-and-script.md) for a complete end-to-end example at the right density.

---

## Non-Negotiable Script Rules

These rules prevent collisions when downstream skills process the script:

- **Camera-visible & mic-audible only**: Write observable physical behavior, concrete props, and diegetic sound—never internal monologue (`she remembers her father and feels torn`) or vague mood adjectives (`cinematic`, `tense`, `epic`).
- **Zero facial choreography or emotion adverbs**: Never write `eyes widen`, `brows furrow`, `mouth trembles`, `tears well`, `sadly`, `angrily`, `nervously`, `looks conflicted`, or `stares into space`. Express pressure through physical terrain, props, and subtextual dialogue so `acting` can build clean performance tasks later.
- **Zero cinematography, lens, or edit jargon**: Never write focal lengths (`35mm`, `85mm`), FOV/T-stops, bokeh/flares, Kelvin values, aspect ratios, camera moves (`dolly in`, `whip pan`), shot labels (`SHOT 1`, `CLOSE ON`), or timed `HARD CUT` grids—leave optics and camera to `anamorphic` and `shotwriter`.
- **Zero downstream prompt syntax or tags**: Never include `ACTING TASK`, `SCENE CONTEXT`, `@Image1`, `<<<image_1>>>`, `[TAG: Obstacle]`, `Causal Anchor:`, negative-prompt lists, or 3-panel sheet instructions.
- **Zero brand, model, director, studio, or IP names**: Never cite cameras/film stocks (`ARRI`, `Kodak`), AI platforms (`Seedance`, `Kling`, `Midjourney`), directors, studios (`Pixar`, `Ghibli`), or copyrighted song titles/lyrics.
- **Clean verbatim dialogue**: Keep dialogue free of inline `[whispers]` or `[laughs]` tags inside spoken lines so downstream lip-sync generators never render bracketed text on screen.
- **Decisive ending & silent listeners**: Give every scene an observable end-state handoff and keep silent listeners physically active in the action lines.

---

## Pre-Delivery Audit (Validate -> Fix -> Repeat)

Before sending the final script to the user, run the bundled linter against the draft:

```bash
python3 scripts/lint_script.py path/to/draft_script.txt   # temp file only; deliver the script in chat
```

Or pipe the draft directly via stdin:

```bash
python3 scripts/lint_script.py --stdin <<'EOF'
...draft script...
EOF
```

Check every reported error and warning (running the linter on the pure script text from `TITLE:` through `FADE OUT.`), plus verify manually:
1. Every character, location, hero prop, and style lock agreed in the interview appears accurately in the script with zero unapproved inventions or `[TBD]` placeholders.
2. Every scene passes `sequencing`'s gates internally (real jeopardy, info return, reversal, value shift), uses concrete physical terrain, carries continuity, and lands on a clear ending beat.
3. The script block contains **strictly the professional script** (`TITLE:` to `FADE OUT.`), followed cleanly by the Stage 7 handoff to `shotwriter` (or `fidicast` / `characterperformance` first).

Only deliver the script once `scripts/lint_script.py` exits with `0` errors and all warnings are resolved or intentionally justified.

---

## Reference Files

- [references/interview-playbook.md](references/interview-playbook.md) — Stage-by-stage question banks, vague-to-specific push tactics, and partial-input routing.
- [references/script-format-and-handoff.md](references/script-format-and-handoff.md) — Full script craft rules and downstream handoff map for `fidicast`, `sequencing`, `acting`, `anamorphic`, `shotwriter`, `characterperformance`, and `videoedit`.
- [examples/sample-interview-and-script.md](examples/sample-interview-and-script.md) — Complete worked example from interview distillation to lint-clean production script.
- [scripts/lint_script.py](scripts/lint_script.py) — Deterministic linter checking required script structure, zero downstream leakage, and prompt-safe script hygiene.

---

## Output contract

This skill delivers **text in the chat**: the finished script as plain text (`TITLE:` through `FADE OUT.`), followed by the Stage 7 handoff to `shotwriter` (or `fidicast` / `characterperformance` first if character sheets are needed). Do not create, save or attach files unless the user asks. The agent does not generate videos or images; the user (or the agent, only if the user asks) takes the resulting prompts to a generator.
