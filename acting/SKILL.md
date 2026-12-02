---
name: acting
description: Directs character performance and writes ACTING TASK blocks so characters read alive and grounded instead of glassy, frozen, flat, or over-acted. Use standalone when fixing a character that reads dead, robotic, stiff, or overplayed in an existing prompt ("make her look less robotic"), writing or refining ACTING TASK blocks, or directing performance, subtext, and eye-work only. For creating full AI video prompts from scratch, shotwriter is the entry point (which calls this skill alongside camera, lighting, and timing). Also consulted by characterperformance for 3-6s video character sheets.
---

# Acting Direction for AI Video

Write `ACTING TASK` blocks that give AI-generated characters active mental work rather than facial choreography. When the mind behind the face pursues a concrete target, video models render natural micro-adjustments instead of glassy stares or caricatured mugging.

**Standalone vs. with `shotwriter`**:
- **Run standalone** when the user wants to fix dead, stiff, or robotic acting in an existing prompt or scene (e.g., *"make her look less robotic"*), write `ACTING TASK` blocks, or get performance and eye-work direction only.
- **With `shotwriter` (or `characterperformance`)**: If the user asks for a **complete, generator-ready video prompt** from a scene idea or vague prompt, load `shotwriter` as the master skill (or `characterperformance` for a 3–6s video character sheet) and feed these `ACTING TASK` blocks into it—do not output an isolated `ACTING TASK` block as if it were a full video prompt.

**Strict scope**: This skill owns character performance only (`ACTING TASK` blocks, eye-work, and stripping bad acting cues from existing prompts). Do not direct camera movement, lenses, lighting, wardrobe, or sound design—leave those to `shotwriter` or dedicated cinematography/audio skills.

## Core Principle

An acting task is a character **invested in a tactic to achieve a goal against an obstacle**. Apply the definitions below literally—do not substitute generic textbook acting summaries, which blur shared scene direction into personal goals or flatten subtext into plot objectives.

- **Direct the pursuit, not facial muscles**: Naming external facial choreography (`brows lift`, `eyes widen`, `mouth trembles`, `aimless darting eyes`) or end-state labels (`looks sad`, `acts shocked`) forces the model to puppet surface expressions with nothing behind them. Physical-channel actions (hands, props, posture) and purposeful target-directed gaze shifts are encouraged.
- **Anchor every beat to a visible target**: A tactic can live entirely in the eyes—checking both of a partner's eyes for a spark of trust, gauging whether they are engaged or drifting, or inspecting an object to decide a test. Pair every internal question with a concrete visual anchor (partner's eyes, hands, an object, a mirror, a window); never leave a beat as untargeted internal thinking (`thinks about the past`, `feels torn`).
- **Never patch dead eyes with lighting**: Catchlights and rim light decorate a blank stare. Fix dead eyes solely by giving the gaze an active question and target.

## Operating Modes

Identify which task the user brought before writing:

- **New scene or performance block**: Run the Ladder below from top to bottom and output the `ACTING TASK` block(s). When integrating into an existing or `shotwriter` prompt, place the block(s) before its timeline.
- **Fixing a dead, flat, or overplayed prompt**: Strip emotion adverbs (`sadly`, `nervously`), facial choreography (`mouth trembles`, `eyes widen`), lighting-eye patches (`bright catchlights`), and negative acting traps (`never glassy/dead`) from the existing prompt so they do not contradict the new task. Replace untargeted stares (`stares into space`) with grounded targets already natural to the scene (a window, doorway, mug, or paper), preserve the user's non-acting lines intact, and insert the `ACTING TASK` block(s) above the timeline.
- **Sparse input (single line, ad premise, or short beat)**: Derive a micro-arc (entry state → shift/ending of the clip) and invent grounded, ordinary personal stakes fitting the premise. Pause to ask one concise question only if the core relationship or dramatic ending is genuinely ambiguous.

## The Ladder (Work Strictly in Order)

Copy and track this sequence internally for every scene:

```markdown
Acting Direction Sequence:
- [ ] 0. Read the whole scene and locate the ending
- [ ] 1. Name the event, shared scene direction, and physical action
- [ ] 2. Derive each character's distinct motive
- [ ] 3. Define each character's personal goal
- [ ] 4. Name the obstacle pressing against the line
- [ ] 5. Write target-directed tactics, eye-work, and beat shifts
- [ ] 6. Run the Pre-Output Audit
```

### 0. Read the Whole Scene First
Never build a task from an isolated line or beat. A task lives across the entire scene—where it holds, where it bends, and where it breaks. Read every line and beat of every character before directing anyone.

### 1. Event, Shared Scene Direction, and Physical Channel
- **The ending names the event**: Read backward from the final beat to identify what actually shifts in the scene. Watch for a **double-meaning last line**—spoken about one thing, meant about another. Every character in frame—including silent or unconscious ones—must participate in or mirror that same event; if anyone stands outside it, the event is named wrong.
- **One shared scene direction**: Name the single, usually unspoken agreement every character plays toward (e.g., *keep this parting painless and cheerful*). For a solo character, name the practical business of the moment (e.g., *finish the morning routine and settle a nagging doubt*).
- **Never assign the film's purpose**: Characters do not play the reveal, the theme, the punchline, or the product benefit. Those land *through* the character's genuine pursuit of their own business.
- **Terrain vs. distinct physical channels**: The surface activity (packing a suitcase, routine rounds, opening mail) is only the **terrain**, not the event. Give each character their own distinct, visible physical channel through that terrain (e.g., one pursues the event through flawless procedure, another through care beyond the checklist) so the invisible task reads on camera.

### 2. Motive (Different Fuel, Same Direction)
Every character pushes the same shared scene direction for a **different private reason** grounded in the given circumstances (e.g., the son stays cheerful *to spare his mother*; the mother stays cheerful *out of superstition—tears before a journey bring bad luck*). Same vector, different fuel makes performances distinct while unifying the scene.
- **Pick one sharp hypothesis**: Multiple motives can push the same direction with completely different color—commit to one decisive reason rather than blending vague impulses.
- **Honor given circumstances**: A character who is already complicit in a compromised situation cannot play a moral innocent; derive the motive from who they actually are right now.

### 3. Goal (The Personal Fight)
Translate the motive into what this character is fighting to make happen right now. Keep it ordinary, personal, and playable—never copy the wording of the shared scene direction.

### 4. Obstacle (The Pressure)
Name what threatens to crack the line and what one slip costs (e.g., *grief pressing to surface; one wet look breaks the pact*). The audience feels the suppressed emotion precisely because the character fights *not* to show it.

### 5. Tactic (Eye-Work and Beat Shifts)
Write the moment-to-moment pursuit as transitive verbs aimed at the partner or physical target, with eye-work stated as purposeful action:
- Checking both of the partner's eyes for a spark of trust, registering after each point whether it landed—engaged, drifting, or about to smirk.
- Measuring the partner, memorizing them, or comparing what the character feels with what the partner shows.
- Stealing quick looks and snapping back to the physical task before being caught.
- Using a mirror to check a flaw, inspecting an object up close, then committing to the test.

Anchor shifts to exact dialogue words, silent beats, or timestamps (`11.0–13.5s`), never shot numbers (`Shot 2`). Subdivide silent stretches lasting longer than 3 seconds into fresh 2–3 second eye-work checks so the model never stalls mid-silence. Where the script calls for it, mark the exact moment a character's fuel runs out and the line breaks—that break *is* the delivery of the scene.

## Canonical Output Templates

Place `ACTING TASK` blocks **before** any timeline or shot description so the video model holds performance intent as global context. Anchor beat shifts to timestamps or exact dialogue words, never shot numbers. Keep `ACTING TASK` focused purely on internal pursuit, eye-work, and performance beats without adding camera, lens, lighting, or audio prose.

Use **positive phrasing** in `PERFORMANCE CONTINUITY`—avoid negative prohibitions like *"never a glassy stare"*, because video models often attend to forbidden tokens (`glassy`, `frozen`, `dead`) and accidentally render them.

### Solo Character (Reactions, Discoveries, Ads)

```text
ACTING TASK — [NAME]
SCENE DIRECTION (unspoken): [one-line practical business of the moment]
MOTIVE: [private reason driving this direction]
GOAL: [personal, playable fight inside the clip]
OBSTACLE: [what resists or threatens the goal]
TACTIC: [step-by-step pursuit through the physical action, with target-directed eye-work]
MOMENT TO MOMENT: [omit if single continuous beat; otherwise list 2–3s timestamp/cue shifts]
- [0.0–3.0s] — [transitive verb on target + what the eyes check]
- [3.0–6.0s] — [adjustment on target or point where the line breaks]
PERFORMANCE CONTINUITY: gaze stays actively engaged on the current target and question; natural blinking and unforced breathing continue throughout.
```

### Two or More Characters (Dialogue, Confrontations, Listeners)

Write one block per visible character, including silent listeners. For stronger tension in two-character scenes, build a **contrast pair** mirrored on one essential axis (see [Directing Patterns](references/directing-patterns.md)).

```text
ACTING TASK — [NAME]
SCENE DIRECTION (shared, unspoken): [same one-line agreement across all characters]
MOTIVE: [this character's distinct fuel]
GOAL: [this character's personal fight, worded differently from scene direction]
OBSTACLE: [what presses against the line and what one crack costs]
TACTIC: [what they do to the partner through the physical action, with purposeful eye-work]
MOMENT TO MOMENT:
- "[dialogue words]" / [timestamp] — [transitive verb aimed at partner + what the eyes check]
- [silent beat] / [timestamp] — [adjustment after reading the partner's response]
- [optional: timestamp/line where the line breaks]
PERFORMANCE CONTINUITY: gaze stays actively locked on the partner or physical task; natural blinking and unforced breathing continue throughout.
```

## Non-Negotiable Rules

- **Transitive verbs on targets**: Aim every verb at the partner or a concrete physical anchor. Replace emotion adjectives/adverbs (`sadly`, `angrily`, `nervously`) with the task that generates the state.
- **Zero facial choreography**: Keep `brows lift`, `lips quiver`, `eyes widen`, and `tears well` out of the block and surrounding prompt. External physiological cues belong only in `PERFORMANCE CONTINUITY`.
- **Play the direction, never the emotion**: Tension lives in the gap between the direction and the obstacle.
- **Direct every silent listener**: Listeners are active participants (`test whether he is bluffing`, `wait for the catch`), with fresh gaze checks every 2–3 seconds during silence.
- **Play comedy dead-straight**: Total sincerity toward an absurd goal creates the laugh; mugging kills it.

## Pre-Output Audit (Validate -> Fix -> Repeat)

Inspect every drafted block—and any surrounding prompt text—against these checks before returning output:

1. **Whole-scene integrity & channels**: Does the event match the ending (including any double-meaning last line), include every character (even silent/unconscious ones), and give each character a distinct physical channel through the shared terrain?
2. **No film purpose leakage**: Is every character playing their own life rather than the reveal, theme, joke, or product claim?
3. **Grounded motives & distinct goals**: Do all characters share one scene direction while holding distinct, single-hypothesis motives faithful to given circumstances (no false innocence) and differently worded personal goals?
4. **Target-directed eye-work**: Does every `TACTIC` and beat anchor the eyes to a visible target (and subdivide silences >3s)?
5. **Clean of choreography & negative traps**: Are emotion adjectives, facial micromanagement, lighting eye-fixes, and negated acting tokens (`never frozen/glassy/dead`) completely absent from both the block and shot/timeline?
6. **Strict acting scope & placement**: Are blocks placed above any existing timeline, keyed by timestamps/dialogue (never shot numbers), free of invented camera/lighting/audio direction, and free of contradictory acting cues in any surrounding prompt text?

If any check fails, rewrite the offending line and re-audit before finishing.

## Deep Guides & Examples

- **Terrain vs. physical channels, motive hypotheses, contrast pairs, eye-work verb bank, listeners, comedy, and AI failure diagnostics**: See [Directing Patterns](references/directing-patterns.md).
- **Complete formatted blocks (solo, two-character, listener, and before/after prompt repair)**: See [Worked ACTING TASK Examples](examples/acting-task-examples.md).

---

## Output contract

This skill delivers **text, never files**: `ACTING TASK` blocks for the prompt, written in the chat so `shotwriter` (or the user) can paste them into a generator prompt. The agent does not generate videos or images.
